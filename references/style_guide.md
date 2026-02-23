# Video-to-Article Style Guide

## Core Principles

### 1. Fidelity to Source

- **Preserve exact quotes** - Never paraphrase speaker words
- **Maintain context** - Keep questions and responses together
- **Note non-verbal cues** - Mark laughter, pauses, emphasis
- **Capture tone** - Convey speaker's style and personality

### 2. Reader Experience

- **Easy to scan** - Clear sections and subsections
- **Key insights first** - Summary and takeaways at top
- **Quotable moments** - Standout quotes highlighted
- **Navigable** - Timestamps and chapter markers

### 3. Information Density

- **Complete but concise** - Include all substance, skip filler
- **Contextual links** - Resources mentioned are captured
- **Visual structure** - Use formatting to guide reading
- **Multiple entry points** - Summary for skimmers, full text for deep readers

---

## Formatting Standards

### Speaker Attribution

Always clearly identify who is speaking:

```markdown
**Interviewer Name**: Question or statement

**Speaker Name**: Response content...

**Panelist 2**: Interjection or comment
```

For single-speaker talks:

```markdown
**[00:15:30] Speaker Name**: Content at 15 minutes 30 seconds
```

### Timestamps

Include timestamps for:
- Section boundaries
- Key quotes
- Topic transitions
- Resources mentioned

Formats:
- Short videos (<1 hour): [MM:SS]
- Long videos (>1 hour): [HH:MM:SS]

### Context Annotations

Mark non-verbal elements:

```markdown
*[Laughter]*

*[Pause]*

*[Audience applause]*

*[Shows slide: "Diagram Title"]*

*[crosstalk]* - When multiple speakers talk at once

*[inaudible]* - When audio is unclear
```

### Quote Formatting

For standout quotes:

```markdown
> "Exact quote from the speaker with proper punctuation"
> — **Speaker Name** [MM:SS]
```

For inline quotes:

```markdown
**Speaker**: ...as he famously said, "exact quote within context." ...
```

---

## Content Organization

### Interview Structure

1. **Header** - Metadata (title, speaker, source, date)
2. **Summary** - 2-3 paragraphs overview
3. **Key Insights** - 3-5 bullet points
4. **Interview Sections** - Grouped by topic
5. **Notable Quotes** - Standout moments
6. **Resources** - Books, links, tools mentioned
7. **Chapters** - Timestamp table (for long content)
8. **Related Content** - Further reading

### Talk/Presentation Structure

1. **Header** - Metadata
2. **Summary** - Overview
3. **Key Takeaways** - Main points numbered
4. **Transcript Sections** - By topic with timestamps
5. **Visuals** - Description of slides/diagrams
6. **Resources** - Links and references
7. **Q&A** - If applicable, separate section

### Panel Discussion Structure

1. **Header** - With all panelists listed
2. **Panelist Bios** - Brief intro for each speaker
3. **Summary**
4. **Key Insights**
5. **Discussion Sections** - By topic
6. **Individual Highlights** - Notable quotes per speaker
7. **Resources**

---

## Editing Guidelines

### What to Remove

- **Filler words** - "um", "uh", "like" (when excessive)
- **False starts** - "I mean, I think..." → "I think..."
- **Repetitions** - Repeated phrases for emphasis (keep one)
- **Transition chatter** - "So anyway...", "Moving on..."
- **Off-topic segments** - Unless relevant to main theme

### What to Keep

- **Exact wording** - Preserve speaker's phrasing and style
- **Personal anecdotes** - Stories illustrate character
- **Technical details** - Specifics matter
- **Questions** - Context is crucial
- **Reactions** - Laughter, pauses convey meaning

### What to Add

- **Context notes** - Explain references that might be obscure
- **Links** - Make resources clickable
- **Timestamps** - Help readers navigate
- **Headings** - Organize by topic
- **Pull quotes** - Highlight best moments

---

## Style Preferences

### Voice and Tone

- **Neutral** - Let speakers speak for themselves
- **Respectful** - No mocking or editorializing
- **Clear** - Avoid jargon unless speaker uses it
- **Engaging** - Good flow encourages reading

### Formatting Consistency

- Use **bold** for speaker names consistently
- Use > blockquotes for standalone quotes
- Use `code` for technical terms or file paths
- Use ### for section headings (## for main sections)
- Leave blank lines between speakers

### Link Style

Always include descriptive text:

```markdown
Good:  Check out [Gwern's article on spaced repetition](https://gwern.net/Spaced-repetition)
Bad:   Check out this: https://gwern.net/Spaced-repetition

Good:  His book ["The Innovator's Dilemma"](https://example.com) revolutionized...
Bad:   His book "The Innovator's Dilemma" (https://example.com) revolutionized...
```

---

## Quality Checklist

Before publishing, verify:

- [ ] Speaker names spelled correctly
- [ ] URLs are functional
- [ ] Timestamps are accurate
- [ ] Quotes are exact (not paraphrased)
- [ ] Context notes are appropriate
- [ ] Summary accurately represents content
- [ ] Key insights reflect main arguments
- [ ] Formatting is consistent throughout
- [ ] Source attribution is clear
- [ ] No sensitive/private information exposed

---

## Common Patterns

### Handling Interruptions

```markdown
**Speaker A**: I think the key point is—

*[interruption]*

**Speaker B**: But what about—

**Speaker A**: Let me finish. The key point is...
```

### Handling Cross-talk

```markdown
*[crosstalk - multiple speakers]*

**Moderator**: Let's go one at a time. Alice?

**Alice**: As I was saying...
```

### Handling Inaudible Sections

```markdown
**Speaker**: ...and then we found that [inaudible] was really the key factor.

Or:

**Speaker**: ...and then we found that *[audio unclear: possibly "the timing"]* was...
```

### Handling Code/Tech Content

```markdown
**Speaker**: Here's how you do it:

```python
def example():
    return "Hello World"
```

As you can see, the key is...
```

### Handling Visual References

```markdown
**Speaker**: [Shows slide: "Architecture Diagram"]

As you can see in this diagram, we have three main components...
```

---

## Special Cases

### Multiple Episodes/Series

If converting a series:
- Create index page linking all episodes
- Number episodes clearly
- Note chronological or thematic order
- Cross-reference between related episodes

### Non-English Content

If source is non-English:
- Note original language
- Indicate if subtitles or translation
- Note translation quality
- Keep original speaker names/terms in brackets

### Sensitive Topics

If content is sensitive:
- Add content warning at top if needed
- Handle controversial statements neutrally
- Provide context for disputed claims
- Include multiple viewpoints if applicable

---

## Examples of Good Practice

### Example 1: Clear Speaker Attribution

```markdown
## The Decision to Drop Out

**Cel**: So what made you decide to leave school?

**Gabriel**: It wasn't really a decision. More like things just happened. 
My cousin called me one day and said...

*[pause]*

I was like, dude, I have a big party tonight. But he said no, so I took the next bus to Stockholm and never went back.

**Cel**: Just like that?

**Gabriel**: Just like that.
```

### Example 2: Key Quote with Context

```markdown
On the speed of learning with AI:

> "People say education will change, but I can barely take seriously a university that doesn't have AI as part of the curriculum. It is actually insane that this is not a course that is taught from when you are 2 years old."
> — **Gabriel Peterson** [23:45]

He elaborates that universities no longer monopolize basic knowledge, as AI can provide any foundational information.
```

### Example 3: Resource Capture

```markdown
## Resources Mentioned

### Books That Influenced Him
- [**"Superintelligence"**](https://example.com) by Nick Bostrom - Introduced him to AI existential risk
- [**"Life 3.0"**](https://example.com) by Max Tegmark - Swedish perspective on AI future

### Tools Used
- [**ChatGPT**](https://chat.openai.com) - For recursive learning
- [**Cursor**](https://cursor.sh) - AI-powered code editor he recommends

### People Mentioned
- **Nick Bostrom** - Philosopher at Oxford
- **Max Tegmark** - Physicist at MIT
```

---

## Final Notes

Remember: The goal is to make video content **accessible, searchable, and quotable**. A good article lets readers:

1. Quickly understand what was discussed (summary)
2. Find specific moments (timestamps)
3. Share key insights (quotes)
4. Explore resources (links)
5. Decide if they want to watch the full video (accurate representation)

When in doubt, prioritize **accuracy and completeness** over polish.
