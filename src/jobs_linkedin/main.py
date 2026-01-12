#!/usr/bin/env python
# Prevent python-dotenv parsing errors from terminating imports (safe monkeypatch)
try:
    import dotenv

    def _safe_load_dotenv(*a, **k):
        try:
            return dotenv.load_dotenv(*a, **k)
        except Exception:
            return False

    dotenv.load_dotenv = _safe_load_dotenv
except Exception:
    # If dotenv isn't available or monkeypatch fails, continue without blocking imports
    pass

import sys
from jobs_linkedin.crew import JobsLinkedinCrew


def run():
    # Replace with your inputs, it will automatically interpolate any tasks and agents information
    inputs = {"applicant_resume": """
TIAGO BOATTO CARVALHO
Web Designer - Front-End Developer
Location: Araçatuba, São Paulo, Brazil
Phone: +55 18 98114-2927
Email: tiago_carvalho07@yahoo.com.br
LinkedIn: https://www.linkedin.com/in/tiago-carvalho-ux/
Portfolio: https://portifolio-tiago-2025.vercel.app/

PROFESSIONAL SUMMARY
Front-End Developer and Web Designer with expertise in creating responsive interfaces and user experience (UX/UI). 
Specialized in developing modern web applications using React, JavaScript, and TypeScript. Focused on personalized 
visual solutions, SEO optimization, and performance. Experience in graphic design and digital advertising materials creation.

TECHNICAL SKILLS
Programming Languages: HTML5, CSS3, JavaScript (ES6+), TypeScript
Frameworks & Libraries: React, Node.js, TailwindCSS
Design Tools: Figma, Adobe Photoshop, Adobe Illustrator
Other: SEO, Responsive Web Design, UI/UX Design, Web Performance Optimization, Git/GitHub

PROFESSIONAL EXPERIENCE

Freelance Front-End Developer (January 2024 - Present)
- Development of responsive websites using React, HTML5, CSS3, and JavaScript
- Creation of modern interfaces with focus on UX/UI design
- Performance and SEO optimization for better ranking
- Collaboration with clients for digital visual identity development
- Use of Figma for prototyping and design systems

Web Designer - Independent Projects (September 2023 - December 2023)
- E-commerce platform redesign resulting in 40% increase in conversion rate
- Responsive design implementation increasing mobile traffic by 50%
- Web performance optimization improving loading time by 35%
- Creation of digital advertising materials using Adobe Creative Suite

Commercial Consultant - Getnet Technology (April 2012 - March 2014)
- Sales of technological solutions for payment processing
- Technical support and sales team training
- Customer service and Getnet product implementation
- Corporate client relationship development

FEATURED PROJECTS
- Responsive E-commerce: React, TypeScript, TailwindCSS (40% conversion increase, 50% mobile traffic increase)
- Corporate Website: HTML5, CSS3, JavaScript, SEO (35% loading time improvement, 25% ranking improvement)
- Design System Components: Figma, React, TailwindCSS (reusable component library)

EDUCATION
- Web Developer Professional Program (January 2023 - September 2023)
- Bachelor's Degree in Business Administration with Foreign Trade Specialization - Unitoledo University (2007)

CERTIFICATIONS
- Front-End Web Development (2023)
- React Developer Certification
- Adobe Certified Expert - Photoshop

LANGUAGES
Portuguese (Native), English (Intermediate), Spanish (Intermediate)

ADDITIONAL INFORMATION
Available for remote and on-site work. Experience with agile methodologies. Knowledge of web accessibility 
principles (WCAG). Interest in emerging technologies and continuous learning.
        """
    }
    JobsLinkedinCrew().crew().kickoff(inputs=inputs)


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {"applicant_resume": "AI LLMs"}

    try:
        JobsLinkedinCrew().crew().train(
            n_iterations=int(sys.argv[1]), 
            filename="trained_agents_data.pkl",
            inputs=inputs
        )
    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")


if __name__ == "__main__":
    train()