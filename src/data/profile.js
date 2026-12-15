export const profile = {
  name: 'Janith Ganepola',
  role: 'Associate Technical Lead',
  company: 'SyscoLABS Technologies (Pvt.) Ltd.',
  email: 'janithgan@gmail.com',
  phone: '+94 71 389 3895',
  location: 'Colombo, Sri Lanka',
  linkedin: 'https://linkedin.com/in/janithganepola',
  github: 'https://github.com/JanithGan',
  statement: 'Software engineering and technical leadership professional with experience designing, developing, and supporting scalable, high-performance software systems. Skilled in solution design, REST and GraphQL API development, Node.js and Java microservices, React.js front-end development, event-driven systems, and production support. Delivers end-to-end product features through Agile engineering practices, maintainable software, and continuous improvement.',
  experience: [
    {
      role: 'Associate Technical Lead', organization: 'SyscoLABS Technologies (Pvt.) Ltd.', period: 'May 2022 — Present', type: 'Full time',
      context: 'Sysco Shop E-commerce (Customer Experience — US)',
      bullets: [
        'Built and optimized GraphQL and REST APIs with Node.js and Java microservices for scalability and maintainability.',
        'Developed React.js front ends for ordering, checkout, and delivery workflows.',
        'Designed event-driven messaging systems for consistent, efficient data processing.',
        'Delivered product recommendation and order notification/email features to improve user engagement.',
        'Provided on-call production support, helping maintain 99% SLA site reliability.'
      ]
    },
    {
      role: 'Software Engineer — Intern', organization: 'WSO2 Lanka (Pvt.) Ltd.', period: 'Oct 2020 — Mar 2021', type: '6 months',
      context: 'Identity and Access Management (IAM)',
      bullets: ['Developed an Angular OAuth 2.0 / OpenID Connect (OIDC) authentication SDK for WSO2 Asgardeo cloud identity-as-a-service (IDaaS) integration.']
    }
  ],
  education: [
    { degree: 'M.Sc. in Advanced Software Engineering', school: 'University of Westminster, UK', period: 'Mar 2024 — Present', note: 'Reading' },
    { degree: 'B.Sc. Engineering Honours (Electrical & Electronic)', school: 'University of Moratuwa, Sri Lanka', period: 'Aug 2017 — Jul 2022', note: 'CGPA: 3.97/4.20 · Dean’s List' },
    { degree: 'G.C.E. Advanced Level Examination (Maths)', school: 'Nalanda College, Colombo 10, Sri Lanka', period: 'Aug 2016', note: 'District Rank 7 · Island Rank 23 · Z-Score 2.6931' }
  ],
  certifications: [
    { title: 'Associate Member (AMIE)', issuer: 'Institution of Engineers Sri Lanka (IESL)', period: '2018 — Present' },
    { title: 'IELTS (English Proficiency)', issuer: 'Band 8', period: 'Jul 2023' },
    { title: 'Google Cloud Platform Fundamentals', issuer: 'Cloud Infrastructure', period: 'Jul 2020' }
  ],
  softSkills: ['Technical leadership', 'Solution design', 'Agile collaboration', 'Continuous learning', 'Engineering excellence'],
  projects: [
    {
      name: 'Sysco Shop E-commerce',
      subtitle: 'Customer Experience — US',
      period: 'May 2022 — Present',
      description: 'Selected work across APIs, React.js ordering and checkout flows, event-driven messaging, product recommendations, order notifications, and production reliability.',
      technologies: ['Node.js', 'Java', 'GraphQL', 'REST', 'React.js', 'Kafka', 'Avro']
    },
    {
      name: 'WSO2 Asgardeo Authentication SDK',
      subtitle: 'Identity and Access Management',
      period: 'Oct 2020 — Mar 2021',
      description: 'Developed an Angular OAuth 2.0 / OpenID Connect (OIDC) authentication SDK for WSO2 Asgardeo cloud IDaaS integration.',
      technologies: ['Angular', 'OAuth 2.0', 'OpenID Connect', 'IAM']
    }
  ],
  skillGroups: [
    { id: 'languages', label: 'Languages', skills: [
      { name: 'JavaScript', icon: 'javascript', color: '#f7df1e', group: 'languages' }, { name: 'TypeScript', icon: 'typescript', color: '#3178c6', group: 'languages' }, { name: 'Java', icon: 'java', color: '#ed8b00', group: 'languages' }, { name: 'Python', icon: 'python', color: '#3776ab', group: 'languages' }, { name: 'C / C++', icon: 'cplusplus', color: '#659ad2', group: 'languages' }, { name: 'Go', icon: 'go', color: '#00add8', group: 'languages' }
    ]},
    { id: 'frameworks', label: 'Frameworks & APIs', skills: [
      { name: 'Node.js', icon: 'nodedotjs', color: '#539e43', group: 'frameworks' }, { name: 'Express', icon: 'express', color: '#aeb7c7', group: 'frameworks' }, { name: 'Spring Boot', icon: 'springboot', color: '#6db33f', group: 'frameworks' }, { name: 'Apollo GraphQL', icon: 'apollographql', color: '#a77aff', group: 'frameworks' }, { name: 'React', icon: 'react', color: '#61dafb', group: 'frameworks' }, { name: 'Angular', icon: 'angular', color: '#dd0031', group: 'frameworks' }, { name: 'Redux', icon: 'redux', color: '#764abc', group: 'frameworks' }
    ]},
    { id: 'cloud', label: 'Cloud & data', skills: [
      { name: 'AWS', icon: 'amazonwebservices', color: '#ff9900', group: 'cloud' }, { name: 'Google Cloud', icon: 'googlecloud', color: '#4285f4', group: 'cloud' }, { name: 'Firebase', icon: 'firebase', color: '#ffca28', group: 'cloud' }, { name: 'SQL / NoSQL', icon: 'database', color: '#20c997', group: 'cloud' }, { name: 'Redis', icon: 'redis', color: '#dc382d', group: 'cloud' }, { name: 'Kafka', icon: 'apachekafka', color: '#f5f5f5', group: 'cloud' }, { name: 'Avro', icon: 'apacheavro', color: '#f4bd50', group: 'cloud' }
    ]},
    { id: 'delivery', label: 'Delivery & tools', skills: [
      { name: 'Docker', icon: 'docker', color: '#2496ed', group: 'delivery' }, { name: 'Kubernetes', icon: 'kubernetes', color: '#326ce5', group: 'delivery' }, { name: 'Jenkins', icon: 'jenkins', color: '#d24939', group: 'delivery' }, { name: 'GitHub Actions', icon: 'githubactions', color: '#e6edf3', group: 'delivery' }, { name: 'Jest', icon: 'jest', color: '#c63d14', group: 'delivery' }, { name: 'JUnit', icon: 'junit5', color: '#25a162', group: 'delivery' }, { name: 'Git', icon: 'git', color: '#f05032', group: 'delivery' }, { name: 'Jira', icon: 'jira', color: '#2684ff', group: 'delivery' }, { name: 'GitHub Copilot', icon: 'githubcopilot', color: '#e6edf3', group: 'delivery' }, { name: 'Claude', icon: 'claude', color: '#d97757', group: 'delivery' }, { name: 'Cursor', icon: 'cursor', color: '#dfe8f3', group: 'delivery' }
    ]}
  ]
};
