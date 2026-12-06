# Remonstrance and Punishable Speech in the Qing Veritable Records
James, Tony, and Wenqian
DHG502 Final Project · 1723–1795

## Abstract

This study examines how the Qing *Veritable Records* represented official criticism and punishable speech under Yongzheng and Qianlong. It analyzes 93,046 dated entries using normalized frequencies, entry prevalence, character-window collocations, and close reading. Qianlong’s first ten reign years account for 59 of 83 occurrences of 言路 and 43 of the 65 entries containing it. The term 逆詞 appears from years 11–20 and reaches its highest rate in years 21–30 by both measures. Case readings show that Yongzheng condemned particular writings as slander and that Qianlong defended selected avenues for official criticism and publication while prosecuting particular writings. The decade-level findings trace a shift from early emphasis on official consultation to greater prominence of accusations of seditious writing in the edited chronicle.

## Introduction

How did the Qing court’s official chronicle distinguish admonition it could solicit from writing it could punish? In this Manchu-ruled, multilingual empire, the distinction marked an institutional boundary. A censor who reported corruption could claim to serve the throne by speaking directly. Someone who circulated a poem, printed a dictionary, or repeated a rumor could be judged through a different set of categories. The court defined who could speak, through what channels, and with what consequences.

Ying-kit Chan situates Qing censorial remonstrance in an official tradition that praised candid advice while treating factional and self-serving complaints with suspicion (2018, 110–12). Pamela Kyle Crossley’s study of the *Dayi juemi lu* 大義覺迷錄 places the Zeng Jing affair in a dispute over Manchu political legitimacy and the relationship between civilization and descent (2012, 63–67). The circulation of Yongzheng’s response converted a prosecution into an occasion for public instruction. Goodrich’s study places Qianlong’s literary prosecutions within a wider history of book censorship (1935).

The analysis asks whether the vocabulary of official consultation became less prominent, when accusations of seditious writing became more visible, and which contexts distinguish those changes from the continuous business of punishment. The principal comparison follows Qianlong in six equal intervals of reign years. Yongzheng provides a comparison across the two compiled records. The hypothesis is that the mid-century prosecutions became visible in particular descriptions of offenses and that a general punishment term such as 治罪 would be a poor proxy for that development.

## Dataset and source criticism

The corpus draws on the Chinese-language plain-text transcriptions of the *Shizong shilu* 世宗實錄 and *Gaozong shilu* 高宗實錄 in the Daizhige mirror. It includes the dated wording from Yongzheng years 1–13 and Qianlong years 1–60, which begin in 1723 and 1736 respectively. The change of reign titles followed the lunar calendar. The accession months recorded under the preceding era and the years after Qianlong’s abdication fall outside the quantitative series. Two passages from Qianlong’s accession transition serve as dated historical examples. The repository records the exact upstream paths, commit and checksums for both files.

The raw files contain opening and closing juan headings, lists of compilers, and duplicate blocks. The parser identifies volume boundaries from the title. It recognizes line-initial dates with an era, reign year, cyclical designation, and month, then checks the cyclical designation against the reign year. The last valid date heading carries forward to the following entries. The Yongzheng file repeats the contents headed juan 52 where juan 53 would be expected. Other juan numbers in the mirror can be missing or repeated. Exact adjacent duplicate blocks are excluded, and the published index preserves the original labels and source lines. A Qianlong heading in juan 456 gives year 18 with a cyclical designation for year 19 and is flagged. The surrounding valid headings place the passage within the same ten-year bin either way.

The resulting corpus comprises 9,400 Yongzheng entries with 1,103,314 Han characters and 83,646 Qianlong entries with 11,426,830 Han characters. An entry is a transcription unit demarcated by a date heading or the circle that introduces a chronicle item. It can reproduce, summarize, or combine several historical documents. Full-reign rates account for the different volumes of text.

The National Palace Museum (n.d.) describes the *shilu* as an official compilation produced under a successor, prepared in Chinese, Manchu, and Mongolian. The Chinese version therefore preserves a selected record of imperial government. Quoted orders bear an imperial voice, while the choice to include, arrange, or paraphrase source material belongs to the compilers. An editorially prominent episode can leave numerous occurrences through repeated reports and orders. Moreover, a Chinese term cannot stand in here for its possible counterparts in the other language editions.

The 1930s collection *Qingdai wenziyu dang* 清代文字獄檔 groups case materials retrospectively and draws on Grand Council records, returned palace memorials, and the *Veritable Records*. Its editorial notes describe omitting material repeated within a dossier (Beiping Palace Museum 1931–34). Its online contents preview supplies dossier headings for Wang Zhaoji and Hu Zhongzao. Some headings refer back to the *shilu*, so the case evidence table records overlap and the statistics use the two *shilu* files.

## Methods

The main method is collocation, with an exact-string frequency audit to establish whether each target can support comparison. A small published mapping folds relevant traditional and simplified characters into one search form, including 諫, 謗, and 訕. The standard term is 納諫, with 諫 meaning to remonstrate. Counts preserve the written sequence of each target and cannot bridge punctuation or a line break. They are scaled to 100,000 Han characters in each period. Single-character targets can overlap longer forms, so the counts of 諫 and 納諫 are reported separately and never added as a combined measure.

For each focal target, the analysis collects overlapping two-character strings from up to ten Han characters on either side. Removing non-Han characters inside the window lets the context run across short clauses within an entry. Left and right bigrams are computed separately, so they cannot cross the target or join different entries. A second run expands the window to twenty characters. Tables report raw bigram occurrences and the number per hundred target hits. A target window can supply a collocate twice, so this measure describes token density. For selected markers with at least three co-occurrences, the output also gives the base-two log of the ratio between the bigram’s share of window positions and its share of background positions in the same period. It is a descriptive ratio without a significance test.

The analysis prioritizes readings of complete passages. Two-character strings can cut across words, and a repeated formula in one affair can yield a strong local association. Concordances retain the original transcription, entry identifier, and line locator for checking such patterns. The frequency analysis also compares the full corpus with a subset whose openers explicitly mark an item as an edict. This rule captures consistently marked orders and misses some embedded or irregularly marked ones. The comparison tests whether the main chronology persists in a more narrowly defined group of entries.

To assess the effect of repetition within entries, the analysis also counts the distinct entries containing each target. Entry prevalence uses all dated entries in the period as its denominator and is expressed per 100 entries. The repository provides exact 95% Poisson intervals for character-normalized occurrence rates and 95% Wilson intervals for entry prevalence. For entry-level collocation, an entry contributes once when the collocate lies within the specified window of any occurrence of the target in that entry. The denominator is all entries containing that target.

## Analysis

### The decline of a vocabulary of consultation

@table1

Across the full reign, 言路 occurs 0.73 times per 100,000 Han characters in the Qianlong record (95% CI 0.58–0.90) and 0.91 times in the Yongzheng record. Entry prevalence is 0.078 and 0.074 per 100 entries, respectively. The size and direction of the reign-wide difference depend on the measure. Within Qianlong, 59 occurrences fall in 43 entries in years 1–10. Those 43 entries account for 66.2% of the 65 entries containing 言路 across the reign. Its rate drops from 3.38 per 100,000 Han characters in years 1–10 (95% CI 2.57–4.36) to 0.63 in years 11–20 and remains at or below 0.30 in subsequent intervals. In the explicit-edict subset, the rate falls from 7.48 to 0.95 across the same two intervals (Figure 1). The first decade also accounts for 16 of 30 occurrences of 直言 and 13 of the 26 entries containing it (Table 2). The reign averages conceal this early concentration.

@figure1

Within ten characters of 言路 in early Qianlong, 廣開 occurs 17 times across 59 target hits and in 17 of the 43 target entries (39.5%). 科道 occurs ten times and in ten target entries (23.3%). These neighbors refer to opening avenues for advice and to the censorial offices that use them. In *Gaozong shilu*, juan 13, Qianlong associates opening the avenues with permission for officials to submit sealed memorials. In *Shizong shilu*, juan 30, Yongzheng describes the duty of officials serving in the avenues of speech and asks for men loyal to the state who will speak frankly. The examples locate candor within recruitment and confidential reporting. They also show that officials were expected to speak frankly through specified channels.

無隱 occurs in ten-character windows around 直言 seven times across 21 Yongzheng target occurrences and three times across 30 Qianlong target occurrences. At entry level, those matches occur in 7 of 19 Yongzheng target entries and 3 of 26 Qianlong target entries. One Qianlong occurrence, from year 56, appears in a skeptical discussion of the Tang emperor Taizong and his adviser Wei Zheng (*Gaozong shilu*, juan 1372). Qianlong questions the sincerity of a celebrated historical relationship. The string can therefore record a judgment about a historical precedent, as well as an instruction to officials serving at the time.

### Mid-century accusations and later cases

The narrow term 謗訕 appears six times in five Yongzheng entries and seven times in five Qianlong entries. The Qianlong occurrences fall in the first three decades. 訕謗 occurs eleven times in eleven Qianlong entries, seven of them in years 11–20. Such small counts make the shape of either series sensitive to individual passages and to the choice of written form.

The chronology is clearer for 逆詞. The first Qianlong decade has no matches. Years 11–20 contain 24 occurrences across 18 entries, and years 21–30 contain 62 across 35 entries. In years 21–30, the occurrence rate reaches 3.53 per 100,000 Han characters (95% CI 2.71–4.52) and the entry prevalence reaches 0.236 per 100 entries. Both measures peak in this decade. The term persists through the rest of the reign. 悖逆 rises in years 11–20 and reaches its highest Qianlong rate in years 41–50, with 105 occurrences in 69 entries (0.57% of entries). The explicit-edict comparison retains both features (Figure 1). Since the labels can describe different offenses, their separate trajectories preserve distinctions that a combined count would obscure.

The dossier headings also point to a different kind of writing before Hu Zhongzao. In year 16, the court treated a couplet offered by Wang Zhaoji as an insult to the sages and ordered a formal inquiry (juan 397). The Hu Zhongzao case shows how an accusation could claim continuity with the preceding reign. In Qianlong year 20, the edict preserved in *Gaozong shilu*, juan 484, recalls how the prior emperor dealt with the poems, writings, and diaries of Zha Siting, Wang Jingqi, and Lü Liuliang. It labels them 謗訕 and 大逆 and presents Hu’s verse as an exceptionally sustained offense. The next month’s record, juan 486, specifies execution by beheading after remission of the more severe penalty proposed. The succession matters even more for Zeng Jing. Yongzheng already called Zeng’s conduct slander but distinguished his reliance on rumor from Lü Liuliang’s authorship (*Shizong shilu*, juan 81). Qianlong stopped the expounding of the *Dayi juemi lu*, ordered the return of distributed copies, and ordered Zeng and Zhang Xi executed in his accession months (*Gaozong shilu*, juan 5 and 9). The two treatments demonstrate a difference in disposition within a shared vocabulary of offense.

Later evidence shows the court policing the distinction between objectionable writing and recognized publication. In year 42, after reviewing Wang Xihou’s *Ziguan*, Qianlong treats the listing of taboo imperial names as grounds for a charge of high treason (juan 1043). In year 43, he rejects a proposal that books routinely be approved by educational authorities before publication while explicitly defending penalties in cases such as Wang’s (juan 1054). A further edict in year 43 treats concealment of Xu Shukui’s poems as part of an accusation involving his descendants (juan 1067). The orders show the court asserting a boundary between ordinary scholarly publication and specially classified offenses, and extending scrutiny to the circulation and custody of particular texts. They also qualify any account that makes the court’s book policy move uniformly toward prior restraint.

### Collocations and the scale of a case

@figure2

In years 41–50, 禍福 occurs eight times in ten-character windows around 17 hits for 妄言. At entry level it appears in 7 of the 14 target entries. Five of the eight collocate hits come from entries on Li Wanchun and his associates, a case involving predictions of good or bad fortune and the extraction of money from followers (*Gaozong shilu*, juan 1080–84). The concordance shows how successive court instructions repeated a single investigation. Expanding the window from ten to twenty characters still yields eight hits. Figure 2 therefore brings a case-specific concentration into view, and the passage identifies the conduct at issue.

The general punishment term 治罪 occurs more often in the Yongzheng record than in the Qianlong record under both measures, at 37.80 versus 26.25 occurrences per 100,000 Han characters and 3.47 versus 2.85 matching entries per 100 entries. In both reigns, 從重 is common in ten-character windows around 治罪. It occurs 93 times across 417 Yongzheng target hits and 532 times across 3,000 Qianlong target hits. Within Qianlong, the Board of Punishments, 刑部, becomes more frequent in those windows between the first decade and years 31–40, rising from 2.56 to 13.13 per hundred target hits. The entry-level rate also rises, from 9 of 275 target entries (3.27%) to 54 of 391 (13.81%). A twenty-character window preserves the increase. Punitive procedure was already part of Yongzheng’s ordinary register. The growing prominence of the Board of Punishments near 治罪 documents a change in the procedural wording that the Qianlong chronicle preserves.

@table2

Figure 3 puts occurrence rates and entry prevalence on the same indexed scale within each term. The agreement in the timing of the peaks shows that the concentration of 言路 in the first decade and the later peak of 逆詞 persist after repeated occurrences within entries are collapsed.

@figure3

## Limitations

The counts describe the vocabulary preserved in the Chinese-language *Veritable Records*. Changes in the kinds of court business recorded and in what the compilers selected or condensed can affect rates across decades. Restricting the analysis to explicit edict openers provides a partial check on genre. Missing or mislabelled *juan*, character variants, and transcription punctuation can also change exact matches and collocation windows, especially for rare labels.

Counting each matching entry once reduces the effect of repetition within an entry. A single investigation can still generate several entries, as the Li Wanchun case illustrates. The Poisson and Wilson intervals describe uncertainty under their respective count models. Clustering within cases and editorial selection remain outside those intervals. The small reign-wide difference in 言路 reverses direction when the analysis switches from the character-normalized occurrence rate to the share of entries containing the term, so the argument rests on the pattern within Qianlong. Estimating the incidence of prosecutions would require identifying distinct cases.

A proofread edition would help verify uncertain *juan* and rare forms. Linking edicts, memorials, and dossiers by investigation would show whether the patterns persist when related entries are counted together. Comparing parallel Manchu and Mongolian passages would help establish which distinctions were specific to the Chinese edition.

## Conclusion

The clearest shift occurs within Qianlong’s reign. Its first ten years account for 43 of the 65 entries containing 言路, the official avenues for speaking. The term 逆詞, or seditious words, first appears in years 11–20 and reaches its highest occurrence rate and entry prevalence in years 21–30. That decade contains 35 of the 116 entries that use the term.

Qianlong invoked Yongzheng-era precedents against Hu Zhongzao and ordered Zeng Jing’s execution after his father had spared him. He rejected routine prepublication approval while defending punishment in particular cases. The chronicle records a shift in which kinds of speech the court foregrounded, alongside a continuing distinction between sanctioned criticism and punishable writing.

## AI use statement

OpenAI ChatGPT (Codex) helped locate and verify the transcriptions, build and run the parsing and counting scripts, check counts and source locators, and draft and format the report. Wenqian reports using DeepSeek Harness (deepseek-flash) to develop entry-level counts, intervals, and related checks and figures during revision. See AI-USE.md for processing details and verification.

## Contributor roles

James, Tony, and Wenqian jointly developed the proposal (Conceptualization). James revised the framing and scope of the final report (Writing – review & editing). Tony revised the limitations and conclusion (Writing – review & editing). Wenqian added the entry-level analysis, uncertainty estimates, numerical revisions, and presentation of the results (Formal analysis, Visualization, and Writing – review & editing).

## References

Beiping Palace Museum, Department of Historical Documents (北平故宮博物院文獻館), ed. *Qingdai wenziyu dang* 清代文字獄檔. 1931–34. Editorial notes and partial contents preview. https://lfglib.cn/text/historylib/205640.html

Chan, Ying-kit. 2018. “Corpse Admonition: Wu Kedu and Bureaucratic Protest in Late Qing China.” *Journal of Chinese History* 2 (1): 109–143. https://doi.org/10.1017/jch.2017.14

Crossley, Pamela Kyle. 2012. “The *Dayi juemi lu* 大義覺迷錄 and the Lost Yongzheng Philosophy of Identity.” *Crossroads* 5: 63–80. https://ostasien-verlag.de/zeitschriften/crossroads/cr/pdf/CR_05_2012_063-080_Crossley.pdf

Daizhige corpus, mirrored by Gary Chow. *Shizong shilu* 世宗實錄 and *Gaozong shilu* 高宗實錄. UTF-8 transcriptions, accessed November 26, 2026. Commit 4a6d6f2088825f132521d848c2ea86cf9c9a7620. https://github.com/garychowcmu/daizhigev20

Goodrich, Luther Carrington. 1935. *The Literary Inquisition of Ch’ien-Lung*. Baltimore: Waverly Press. https://openlibrary.org/books/OL6459980M/

National Palace Museum. n.d. “Official Historiographical Compilations.” *Treasures from the National Palace Museum’s Collection of Qing Dynasty Historical Documents*. https://theme.npm.edu.tw/exh108/QingDocuments/en/page-3.html
