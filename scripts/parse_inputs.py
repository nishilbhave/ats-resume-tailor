#!/usr/bin/env python3
"""
parse_inputs.py
Extracts structured data from resume text and JD text.
Usage: python3 parse_inputs.py --resume "..." --jd "..."
       python3 parse_inputs.py --resume-file resume.txt --jd-file jd.txt
"""

import argparse
import json
import re
import sys


def extract_jd_requirements(jd_text):
    """Extract must-haves, nice-to-haves, and keywords from JD."""
    
    # Common JD section patterns
    must_have_patterns = [
        r'(?:required|requirements|must have|you need|qualifications required)[:\s]+(.*?)(?=\n\n|\Z)',
        r'(?:minimum qualifications?)[:\s]+(.*?)(?=\n\n|\Z)',
    ]
    
    nice_to_have_patterns = [
        r'(?:preferred|nice to have|bonus|plus|desired)[:\s]+(.*?)(?=\n\n|\Z)',
    ]
    
    # Common tech keywords to look for
    tech_keywords = [
        'PHP', 'Laravel', 'MySQL', 'PostgreSQL', 'Redis', 'Docker', 'Kubernetes',
        'AWS', 'GCP', 'Azure', 'REST', 'API', 'GraphQL', 'Node.js', 'React',
        'Vue.js', 'Next.js', 'TypeScript', 'JavaScript', 'Python', 'Go', 'Rust',
        'CI/CD', 'Git', 'Linux', 'Nginx', 'Apache', 'Elasticsearch', 'RabbitMQ',
        'Kafka', 'MongoDB', 'Supabase', 'Firebase', 'Terraform', 'Ansible',
        'microservices', 'monolith', 'SOLID', 'TDD', 'DDD', 'Agile', 'Scrum',
        'Jira', 'Confluence', 'Stripe', 'Razorpay', 'payment', 'fintech',
    ]
    
    # Extract years of experience requirements
    exp_pattern = r'(\d+)\+?\s*years?\s*(?:of\s*)?(?:experience|exp)'
    exp_matches = re.findall(exp_pattern, jd_text, re.IGNORECASE)
    
    # Find keywords present in JD
    found_keywords = []
    for kw in tech_keywords:
        if re.search(r'\b' + re.escape(kw) + r'\b', jd_text, re.IGNORECASE):
            found_keywords.append(kw)
    
    # Extract bullet points from JD (likely requirements)
    bullets = re.findall(r'[•\-\*]\s*(.+)', jd_text)
    
    return {
        'keywords': found_keywords,
        'years_required': max([int(y) for y in exp_matches], default=0),
        'raw_bullets': bullets[:20],  # cap at 20
        'raw_text': jd_text,
    }


def extract_resume_sections(resume_text):
    """Extract sections from resume text."""
    
    # Common section headers
    section_patterns = {
        'summary': r'(?:summary|objective|profile|about)[:\s]*\n(.*?)(?=\n[A-Z]{2,}|\Z)',
        'experience': r'(?:experience|employment|work history)[:\s]*\n(.*?)(?=\n[A-Z]{2,}|\Z)',
        'skills': r'(?:skills|technical skills|technologies|stack)[:\s]*\n(.*?)(?=\n[A-Z]{2,}|\Z)',
        'education': r'(?:education|academic)[:\s]*\n(.*?)(?=\n[A-Z]{2,}|\Z)',
        'projects': r'(?:projects|side projects|personal projects)[:\s]*\n(.*?)(?=\n[A-Z]{2,}|\Z)',
    }
    
    sections = {}
    for section, pattern in section_patterns.items():
        match = re.search(pattern, resume_text, re.IGNORECASE | re.DOTALL)
        if match:
            sections[section] = match.group(1).strip()
    
    # Extract years of experience from dates
    date_pattern = r'((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+)?(\d{4})\s*[-–—]\s*((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+)?(\d{4}|Present|Current)'
    date_matches = re.findall(date_pattern, resume_text, re.IGNORECASE)
    
    # Rough total years calc
    total_years = 0
    years = [int(m[1]) for m in date_matches if m[1].isdigit()]
    if years:
        total_years = max(years) - min(years)
    
    # Extract tech mentions from resume
    tech_keywords = [
        'PHP', 'Laravel', 'MySQL', 'PostgreSQL', 'Redis', 'Docker', 'AWS',
        'REST', 'API', 'Node.js', 'React', 'Vue.js', 'Next.js', 'TypeScript',
        'JavaScript', 'Python', 'Git', 'Linux', 'Nginx', 'Supabase', 'Firebase',
        'CI/CD', 'SOLID', 'TDD', 'Agile', 'Scrum', 'Razorpay', 'Stripe',
    ]
    
    resume_keywords = []
    for kw in tech_keywords:
        if re.search(r'\b' + re.escape(kw) + r'\b', resume_text, re.IGNORECASE):
            resume_keywords.append(kw)
    
    sections['_meta'] = {
        'total_years_approx': total_years,
        'keywords_found': resume_keywords,
    }
    
    return sections


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--resume', type=str, help='Resume text')
    parser.add_argument('--jd', type=str, help='JD text')
    parser.add_argument('--resume-file', type=str, help='Path to resume text file')
    parser.add_argument('--jd-file', type=str, help='Path to JD text file')
    parser.add_argument('--output', type=str, default='parsed.json', help='Output JSON path')
    args = parser.parse_args()

    # Load inputs
    resume_text = args.resume
    jd_text = args.jd

    if args.resume_file:
        with open(args.resume_file, 'r') as f:
            resume_text = f.read()

    if args.jd_file:
        with open(args.jd_file, 'r') as f:
            jd_text = f.read()

    if not resume_text or not jd_text:
        print("Error: provide --resume and --jd (or --resume-file and --jd-file)", file=sys.stderr)
        sys.exit(1)

    # Parse
    resume_data = extract_resume_sections(resume_text)
    jd_data = extract_jd_requirements(jd_text)

    # Compute initial keyword overlap
    resume_kws = set(k.lower() for k in resume_data.get('_meta', {}).get('keywords_found', []))
    jd_kws = set(k.lower() for k in jd_data.get('keywords', []))
    overlap = resume_kws & jd_kws
    missing = jd_kws - resume_kws

    output = {
        'resume': resume_data,
        'jd': jd_data,
        'overlap': {
            'matched_keywords': list(overlap),
            'missing_keywords': list(missing),
            'initial_match_pct': round(len(overlap) / max(len(jd_kws), 1) * 100, 1),
        }
    }

    with open(args.output, 'w') as f:
        json.dump(output, f, indent=2)

    print(f"Parsed successfully. Initial keyword match: {output['overlap']['initial_match_pct']}%")
    print(f"Missing keywords: {', '.join(list(missing)[:10])}")
    print(f"Output written to: {args.output}")


if __name__ == '__main__':
    main()
