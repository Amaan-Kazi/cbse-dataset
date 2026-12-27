CREATE TABLE `subjects` (
  `id` integer PRIMARY KEY AUTOINCREMENT,
  `name` text NOT NULL,
  `code` text NOT NULL UNIQUE
);


CREATE TABLE `books` (
  `id` integer PRIMARY KEY AUTOINCREMENT,
  `subject_id` integer NOT NULL,

  `name` text NOT NULL,

  `url` text,
  `direct_url` text,

  CONSTRAINT `fk_books_subject_id_subjects_id_fk` FOREIGN KEY (`subject_id`) REFERENCES `subjects`(`id`)
);


CREATE TABLE `units` (
  `id` integer PRIMARY KEY AUTOINCREMENT,
  `subject_id` integer NOT NULL,

  `number` integer NOT NULL,
  `name` text NOT NULL,
  `marks` integer NOT NULL,

  CONSTRAINT `fk_units_subject_id_subjects_id_fk` FOREIGN KEY (`subject_id`) REFERENCES `subjects`(`id`)
);


CREATE TABLE `chapters` (
  `id` integer PRIMARY KEY AUTOINCREMENT,
  `book_id` integer NOT NULL,
  `unit_id` integer NOT NULL,

  `number` integer NOT NULL,
  `name` text NOT NULL,

  `url` text,

  CONSTRAINT `fk_chapters_unit_id_units_id_fk` FOREIGN KEY (`unit_id`) REFERENCES `units`(`id`),
  CONSTRAINT `fk_chapters_book_id_books_id_fk` FOREIGN KEY (`book_id`) REFERENCES `books`(`id`)
);


CREATE TABLE `topics` (
  `id` integer PRIMARY KEY AUTOINCREMENT,
  `chapter_id` integer NOT NULL,
  `parent_id` integer,

  `number` text NOT NULL,
  `name` text NOT NULL,

  CONSTRAINT `fk_topics_chapter_id_chapters_id_fk` FOREIGN KEY (`chapter_id`) REFERENCES `chapters`(`id`)
);

