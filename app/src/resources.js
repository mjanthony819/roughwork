// roughwork — every link here was opened and checked on 2026-12-22.
// `checked` is stored with the data so a later run can re-verify the list.
export const CHECKED = '2026-12-22';

export const RESOURCES = [
  {
    group: 'CAT itself',
    note: 'The official site is the only sanctioned source for the exam, the mock and the answer keys. IIM does not publish past papers officially, so the official mock is the closest thing to a real paper you can get for free.',
    items: [
      {
        title: 'CAT official website',
        url: 'https://iimcat.ac.in/',
        blurb: 'Registration, information bulletin, admit card, answer keys and the official mock test link (under "Quick Tour" on the home page). Checked live; the site was serving the CAT 2026 cycle.',
      },
    ],
  },
  {
    group: 'MBA foundations, free',
    note: 'For the interview and the first term, not for the exam. All of these are free to read or audit.',
    items: [
      {
        title: 'MIT Sloan first-semester MBA core (OpenCourseWare)',
        url: 'https://ocw.mit.edu/collections/sloan-mba-first-semester-core/',
        blurb: 'The actual first-term core: accounting, managerial economics, statistics, organisational processes. Lecture notes and problem sets, no registration.',
      },
      {
        title: 'Class Central: build an MBA from free courses',
        url: 'https://www.classcentral.com/report/free-online-mba-top-b-schools/',
        blurb: 'A curriculum mapping free courses from twelve business schools onto MBA core subjects, with links and time estimates.',
      },
      {
        title: 'Springboard MBA Essentials',
        url: 'https://www.springboard.com/resources/learning-paths/mba/',
        blurb: 'A free structured path through the usual first-year topics: strategy, marketing, finance, operations, leadership.',
      },
    ],
  },
  {
    group: 'Open textbooks',
    note: 'OpenStax books are peer-reviewed and free forever, which makes them the safest reading list to hand someone.',
    items: [
      { title: 'Introduction to Business', url: 'https://openstax.org/details/books/introduction-business', blurb: 'The overview: forms of business, management, marketing, finance, ethics.' },
      { title: 'Principles of Management', url: 'https://openstax.org/details/books/principles-management', blurb: 'Planning, organising, leading, controlling, with cases.' },
      { title: 'Principles of Marketing', url: 'https://openstax.org/details/books/principles-marketing', blurb: 'Segmentation, positioning, the marketing mix, consumer behaviour.' },
      { title: 'Principles of Finance', url: 'https://openstax.org/details/books/principles-finance', blurb: 'Time value of money, risk and return, capital budgeting, working capital.' },
    ],
  },
];
