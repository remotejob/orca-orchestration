export const LANGS = ["ru", "en"] as const;
export type Lang = (typeof LANGS)[number];

export const other = (lang: Lang): Lang => (lang === "ru" ? "en" : "ru");

/** Path of a page in a language. `page` is the Russian path, such as "/projects/". */
export const href = (lang: Lang, page: string): string => (lang === "ru" ? page : `/en${page}`);

/** Russian lives at the root, English under /en/. Used by every [...lang] route. */
export const langPaths = () => [
  { params: { lang: undefined }, props: { lang: "ru" as Lang } },
  { params: { lang: "en" }, props: { lang: "en" as Lang } },
];

const ru = {
  locale: "ru_RU",
  skip: "К содержанию",
  mainNav: "Основная навигация",
  languageName: "Русский",
  projects: "Проекты",
  about: "Опыт и навыки",
  contact: "Контакты",
  experience: "Опыт работы",
  skills: "Навыки",
  skillsNote: "Число рядом с навыком — опыт в годах.",
  allSkills: "Весь опыт и все навыки",
  languages: "Языки",
  demoShort: "Демо-сайт",
  when: "Когда",
  stack: "Технологии",
  code: "Код на GitLab",
  allProjects: "Все проекты",
  otherProjects: "Другие проекты",
  notFoundTitle: "Такой страницы нет",
  notFoundText: "Возможно, адрес введён с ошибкой или страница переехала.",
  toHome: "На главную",
  /** Section headings every case study must have, in this order. */
  sections: ["Задача", "Подход", "Архитектура", "Результаты", "Ограничения", "Ссылки"],
};

const en: typeof ru = {
  locale: "en_US",
  skip: "Skip to content",
  mainNav: "Main navigation",
  languageName: "English",
  projects: "Projects",
  about: "Experience and skills",
  contact: "Contact",
  experience: "Work experience",
  skills: "Skills",
  skillsNote: "The number next to a skill is years of experience.",
  allSkills: "All experience and skills",
  languages: "Languages",
  demoShort: "Demo site",
  when: "When",
  stack: "Technology",
  code: "Code on GitLab",
  allProjects: "All projects",
  otherProjects: "Other projects",
  notFoundTitle: "There is no such page",
  notFoundText: "The address may be mistyped, or the page may have moved.",
  toHome: "Home page",
  sections: ["Problem", "Approach", "Architecture", "Results", "Limitations", "Links"],
};

export const ui: Record<Lang, typeof ru> = { ru, en };
