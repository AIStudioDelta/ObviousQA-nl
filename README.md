---
pretty_name: "ObviousQA-nl: Nogal Wiedes"
language:
- nl
task_categories:
- question-answering
- multiple-choice
size_categories:
- 1K<n<10K
tags:
- benchmark
- evaluation
- common-sense
- sanity-check
- minimal-pairs
- paraphrase
- translation
license: apache-2.0
source_datasets:
- Heronetic/ObviousQA
dataset_info:
- config_name: all
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: general
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: membership
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: v12_general
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: scenarios
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: conspiracy
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: benchmark200
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: human
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: acronyms
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: topic-animals_plants
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: topic-colors_senses
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: topic-earth_weather
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: topic-everyday_life
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: topic-fiction_nonsense
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: topic-history_people
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: topic-human_body
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: topic-language
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: topic-logic
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: topic-math
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: topic-physical_science
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: topic-society_culture
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: topic-space
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: topic-technology
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
- config_name: topic-time
  features:
  - name: id
    dtype: string
  - name: split
    dtype: string
  - name: subset
    dtype: string
  - name: topic
    dtype: string
  - name: pair_id
    dtype: string
  - name: pair_relation
    dtype: string
  - name: format
    dtype: string
  - name: question
    dtype: string
  - name: choices
    sequence: string
  - name: answer
    dtype: string
  - name: is_paraphrase
    dtype: bool
  - name: paraphrase_of
    dtype: string
  - name: fact_group
    dtype: string
  - name: source
    dtype: string
  - name: source_category
    dtype: string
  - name: source_id
    dtype: string
  - name: duplicate_of
    dtype: string
  - name: original_wording
    dtype: string
  - name: question_en
    dtype: string
  - name: choices_en
    sequence: string
  - name: answer_en
    dtype: string
configs:
- config_name: all
  default: true
  data_files:
  - split: test
    path: data/test.jsonl
  - split: train
    path: data/train.jsonl
- config_name: general
  data_files:
  - split: test
    path: data/subsets/general/test.jsonl
  - split: train
    path: data/subsets/general/train.jsonl
- config_name: membership
  data_files:
  - split: test
    path: data/subsets/membership/test.jsonl
  - split: train
    path: data/subsets/membership/train.jsonl
- config_name: v12_general
  data_files:
  - split: test
    path: data/subsets/v12_general/test.jsonl
  - split: train
    path: data/subsets/v12_general/train.jsonl
- config_name: scenarios
  data_files:
  - split: test
    path: data/subsets/scenarios/test.jsonl
  - split: train
    path: data/subsets/scenarios/train.jsonl
- config_name: conspiracy
  data_files:
  - split: test
    path: data/subsets/conspiracy/test.jsonl
  - split: train
    path: data/subsets/conspiracy/train.jsonl
- config_name: benchmark200
  data_files:
  - split: test
    path: data/subsets/benchmark200/test.jsonl
  - split: train
    path: data/subsets/benchmark200/train.jsonl
- config_name: human
  data_files:
  - split: test
    path: data/subsets/human/test.jsonl
  - split: train
    path: data/subsets/human/train.jsonl
- config_name: acronyms
  data_files:
  - split: test
    path: data/subsets/acronyms/test.jsonl
  - split: train
    path: data/subsets/acronyms/train.jsonl
- config_name: topic-animals_plants
  data_files:
  - split: test
    path: data/topics/animals_plants/test.jsonl
  - split: train
    path: data/topics/animals_plants/train.jsonl
- config_name: topic-colors_senses
  data_files:
  - split: test
    path: data/topics/colors_senses/test.jsonl
  - split: train
    path: data/topics/colors_senses/train.jsonl
- config_name: topic-earth_weather
  data_files:
  - split: test
    path: data/topics/earth_weather/test.jsonl
  - split: train
    path: data/topics/earth_weather/train.jsonl
- config_name: topic-everyday_life
  data_files:
  - split: test
    path: data/topics/everyday_life/test.jsonl
  - split: train
    path: data/topics/everyday_life/train.jsonl
- config_name: topic-fiction_nonsense
  data_files:
  - split: test
    path: data/topics/fiction_nonsense/test.jsonl
  - split: train
    path: data/topics/fiction_nonsense/train.jsonl
- config_name: topic-history_people
  data_files:
  - split: test
    path: data/topics/history_people/test.jsonl
  - split: train
    path: data/topics/history_people/train.jsonl
- config_name: topic-human_body
  data_files:
  - split: test
    path: data/topics/human_body/test.jsonl
  - split: train
    path: data/topics/human_body/train.jsonl
- config_name: topic-language
  data_files:
  - split: test
    path: data/topics/language/test.jsonl
  - split: train
    path: data/topics/language/train.jsonl
- config_name: topic-logic
  data_files:
  - split: test
    path: data/topics/logic/test.jsonl
  - split: train
    path: data/topics/logic/train.jsonl
- config_name: topic-math
  data_files:
  - split: test
    path: data/topics/math/test.jsonl
  - split: train
    path: data/topics/math/train.jsonl
- config_name: topic-physical_science
  data_files:
  - split: test
    path: data/topics/physical_science/test.jsonl
  - split: train
    path: data/topics/physical_science/train.jsonl
- config_name: topic-society_culture
  data_files:
  - split: test
    path: data/topics/society_culture/test.jsonl
  - split: train
    path: data/topics/society_culture/train.jsonl
- config_name: topic-space
  data_files:
  - split: test
    path: data/topics/space/test.jsonl
  - split: train
    path: data/topics/space/train.jsonl
- config_name: topic-technology
  data_files:
  - split: test
    path: data/topics/technology/test.jsonl
  - split: train
    path: data/topics/technology/train.jsonl
- config_name: topic-time
  data_files:
  - split: test
    path: data/topics/time/test.jsonl
  - split: train
    path: data/topics/time/train.jsonl
---

# ObviousQA-nl: Nogal Wiedes

A Dutch translation of [Heronetic/ObviousQA](https://huggingface.co/datasets/Heronetic/ObviousQA), a benchmark of objectively obvious questions that still trip up small or poorly trained language models. The expected score is 100%.

All 3,276 questions (800 test, 2,476 train) are translated. Ids, splits, subsets, topics, pairs, paraphrase links and fact groups are unchanged, so results can be compared item by item with the English original.

| Statement | Answer |
| --- | --- |
| Een wolk is een soort boterham. | Onwaar |
| Een mus is een vogel. | Waar |
| Heeft NASA de Grote Piramide van Gizeh gebouwd? | Nee |

## Loading

```python
from datasets import load_dataset

test = load_dataset("AIStudioDelta/ObviousQA-nl", "all", split="test")
print(test[0]["question"], test[0]["choices"], test[0]["answer"])
```

The configurations are the same as in the original: `all` (default), the eight subsets (`general`, `v12_general`, `benchmark200`, `membership`, `conspiracy`, `acronyms`, `scenarios`, `human`) and the fifteen `topic-*` configurations.

## Fields

The fields are the same as in the original, with `question`, `choices`, `answer` and `original_wording` in Dutch. Three fields keep the English source text:

| Field | Meaning |
| --- | --- |
| `question_en` | The original English question |
| `choices_en` | The original English choices, in the same order as `choices` |
| `answer_en` | The original English answer |

`answer` is always one of `choices`, at the same position as `answer_en` in `choices_en`.

## Evaluation

The original [`eval/evaluate.py`](https://huggingface.co/datasets/Heronetic/ObviousQA/blob/main/eval/evaluate.py) matches the reply against each row's own `choices`, so it works on these files unchanged. For a fully Dutch setup, replace its instruction with:

> Kies precies één van de gegeven antwoordmogelijkheden. Geef alleen het gekozen antwoord, zonder uitleg.

The metrics (item accuracy, pair accuracy, consistency) are computed the same way as in the original.

## Translation

The translation was produced by Claude Opus 5.5 (Anthropic): each unique string was translated in context, next to its pair, paraphrase and answer. A script then merged the strings back and checked the results. 200 samples from the test-set have been reviewed by a human reviewer, and no errors were found. Please report any errors you find in the Community tab and include the question id.

Fixed answer labels were mapped mechanically: True/False → **Waar/Onwaar**, Yes/No → **Ja/Nee**.

The translation follows these rules:

- **The answer key never changes.** Every item keeps the truth value and correct choice of the original.
- **Paraphrases stay paraphrases.** Each paraphrase has a Dutch wording that is different from its original. Minimal pairs keep the same wording apart from the part that differs.
- **Questions about language test Dutch.** Items about spelling, plurals, rhymes, opposites, vowels and consonants, the alphabet or reading direction are rewritten for Dutch, with the same answer. For example:
  - the plural of *mouse* becomes the plural of *stad*;
  - the rhyme for *cat* becomes a rhyme for *kat*;
  - "Written English is read left to right" becomes "Geschreven Nederlands wordt van links naar rechts gelezen".

  Statements about English as a language, such as "English existed before electronic computers were invented", stay about English.
- **Acronyms.** Real acronyms keep their established expansion: English for most (FAQ, DIY, ASAP), Dutch where Dutch has its own form (VN = Verenigde Naties, EU = Europese Unie, AI = artificiële intelligentie). Invented acronyms get Dutch nonsense expansions whose initials match the letters.
- **Units and everyday details.** Dollars become euros, Fahrenheit becomes Celsius or is dropped, gallons become liters, and soccer becomes voetbal. Facts about the United States, its presidents and other places are kept as they are, and names are not changed.

Five pairs of English questions that differ only in small wording details (for example "never been president" and "never served as the president") translate to the same Dutch sentence. They are different items in the original and stay separate rows here.

## Translation pipeline

The translation is built by a small Python package, `obviousqa_nl`, run with [uv](https://docs.astral.sh/uv/). The package and the translation files (`translations/`) are kept in a separate code repository, [AIStudioDelta/ObviousQA-nl on GitHub](https://github.com/AIStudioDelta/ObviousQA-nl), and are not part of this dataset repository. The package has three commands:

```bash
uv run obviousqa-nl export   # download the original and write translation batches
uv run obviousqa-nl check    # compare each Dutch batch with its English batch
uv run obviousqa-nl build    # merge the translations and write data/
```

**1. Export.** The command downloads `Heronetic/ObviousQA` and collects every unique English string: each question, each multiple-choice option and each `original_wording`. Each string is exported only once, so a string that appears in several rows gets one translation everywhere. Rows are sorted so that an original, its paraphrase and its minimal-pair partner sit next to each other. The strings are written in batches of about 250 to `translations/NN.en.tsv`. Each string is preceded by a comment line with the row id, format and correct answer, so it can be translated in context:

```
#	V12-P160-2 multiple_choice answer='Cats'
ecbe15d582	Which is the standard English plural of cat?
```

The key is the first 10 hex characters of the SHA-1 hash of the English text. True/False and Yes/No labels are not exported: the build maps them directly to Waar/Onwaar and Ja/Nee.

**2. Translate.** Each batch has a Dutch file, `translations/NN.nl.tsv`, with one `key<TAB>Dutch text` line per string. `check` reports keys that are missing, extra or duplicated in each batch.

When the same English string needs a different Dutch translation in one particular row, add a line to `translations/overrides.tsv`:

```
row_id<TAB>field<TAB>Dutch text
```

`field` is `question`, `original_wording` or `choice:<index>`. An override takes precedence over the shared translation for that row only.

**3. Build.** The command translates every row of the original train and test files, then checks the result. The build stops and writes nothing if:

- a string has no translation;
- a row has two choices with the same Dutch text;
- a paraphrase has the same Dutch wording as its original.

It prints a warning when two different English questions get the same Dutch text. If the checks pass, it rewrites every file under `data/` from the translated rows, matched by id. This keeps the original's subset and topic files and their row order. The correct answer is taken by position: `answer` is the Dutch choice at the same index as the English answer, so the answer key cannot drift.

## Source and license

ObviousQA is copyright © 2026 Heronetic LLC (Marissa Tanner) and is released under the Apache License 2.0. This translation is a modified version of that dataset. It is released under the same license; see [LICENSE](LICENSE). The changes are: the question, choice, answer and original-wording text is translated into Dutch, and the `question_en`, `choices_en` and `answer_en` fields were added. The review files, leaderboard and figures of the original are not included.

If you use this dataset, please cite the original:

```bibtex
@misc{obviousqa,
  title  = {ObviousQA: A Benchmark of Obvious Questions},
  author = {Tanner, Marissa and {Heronetic LLC}},
  year   = {2026},
  url    = {https://huggingface.co/datasets/Heronetic/ObviousQA}
}
```
