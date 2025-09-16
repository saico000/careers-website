from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    """Home page with career opportunities."""
    jobs = [
        {
            'title': 'Software Engineer',
            'department': 'Engineering',
            'location': 'San Francisco, CA',
            'type': 'Full-time',
            'description': 'Join our engineering team to build cutting-edge software solutions.'
        },
        {
            'title': 'Product Manager',
            'department': 'Product',
            'location': 'New York, NY',
            'type': 'Full-time',
            'description': 'Lead product development and strategy for our key products.'
        },
        {
            'title': 'UX Designer',
            'department': 'Design',
            'location': 'Austin, TX',
            'type': 'Full-time',
            'description': 'Create beautiful and intuitive user experiences.'
        },
        {
            'title': 'Marketing Specialist',
            'department': 'Marketing',
            'location': 'Remote',
            'type': 'Part-time',
            'description': 'Drive marketing campaigns and brand awareness.'
        }
    ]
    return render_template('index.html', jobs=jobs)

@app.route('/job/<int:job_id>')
def job_detail(job_id):
    """Job detail page."""
    # In a real application, this would fetch from a database
    jobs = [
        {
            'id': 1,
            'title': 'Software Engineer',
            'department': 'Engineering',
            'location': 'San Francisco, CA',
            'type': 'Full-time',
            'description': 'Join our engineering team to build cutting-edge software solutions.',
            'requirements': [
                'Bachelor\'s degree in Computer Science or related field',
                '3+ years of experience in software development',
                'Proficiency in Python, JavaScript, or Java',
                'Experience with web frameworks and databases'
            ]
        },
        {
            'id': 2,
            'title': 'Product Manager',
            'department': 'Product',
            'location': 'New York, NY',
            'type': 'Full-time',
            'description': 'Lead product development and strategy for our key products.',
            'requirements': [
                'MBA or equivalent experience',
                '5+ years of product management experience',
                'Strong analytical and communication skills',
                'Experience with agile methodologies'
            ]
        },
        {
            'id': 3,
            'title': 'UX Designer',
            'department': 'Design',
            'location': 'Austin, TX',
            'type': 'Full-time',
            'description': 'Create beautiful and intuitive user experiences.',
            'requirements': [
                'Degree in Design, HCI, or related field',
                '3+ years of UX/UI design experience',
                'Proficiency in design tools (Figma, Sketch, Adobe)',
                'Strong portfolio demonstrating design process'
            ]
        },
        {
            'id': 4,
            'title': 'Marketing Specialist',
            'department': 'Marketing',
            'location': 'Remote',
            'type': 'Part-time',
            'description': 'Drive marketing campaigns and brand awareness.',
            'requirements': [
                'Bachelor\'s degree in Marketing or related field',
                '2+ years of marketing experience',
                'Experience with digital marketing platforms',
                'Strong writing and communication skills'
            ]
        }
    ]
    
    if job_id < 1 or job_id > len(jobs):
        return "Job not found", 404
    
    job = jobs[job_id - 1]
    return render_template('job_detail.html', job=job)

@app.route('/about')
def about():
    """About page."""
    return render_template('about.html')

if __name__ == '__main__':
    # Configure for Replit environment
    app.run(host='0.0.0.0', port=5000, debug=True)