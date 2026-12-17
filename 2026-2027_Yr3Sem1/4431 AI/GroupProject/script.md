[Slide 1]

Hello everyone. Our project is FinPilot, a bilingual chatbot for financial education. We focused on three connected features: RAG for traceable explanations, a clear frontend, and an interactive companion on the web and desktop.

[Slide 2]

This is the actual English workspace. Users can learn financial concepts, run planning calculations, and use browser-supported voice. Local functions handle the numbers, while the language model explains the results.

Let us start with the RAG pipeline.
Speaker 2: RAG Integration and Challenges — Slides 3–6, approximately 60 seconds

[Slide 3]

Our RAG pipeline combines local evidence with reviewed expert knowledge. Saved analyses provide values, timestamps, and data limitations. Fourteen expert knowledge blocks explain financial concepts. The answer keeps local references separate from expert citations.

[Slide 4]

We use BM25 and Chinese character n-grams, then combine their rankings through reciprocal rank fusion, or RRF. The colored code shows this step. The small held-out evaluation measures retrieval, rather than answer accuracy.

[Slide 5]

Two challenges are bilingual wording and unsupported claims. Domain aliases improve matching. Topic-aware citation checks reject sources that fail to support a recognized claim.

[Slide 6]

Here, missing open interest remains null. It never becomes zero. We allow one repair, but these checks cannot guarantee correctness.

Next is the frontend.
Speaker 3: Frontend Design and Challenges — Slides 7–9, approximately 55 seconds

[Slide 7]

Our React homepage introduces the product, while the JavaScript workspace handles real tasks. We designed the interface around readable information, resilient motion, and safe asynchronous updates.

[Slide 8]

These are actual English calculator forms. On narrow screens, headings and controls adapt to the available space. Request IDs prevent old calculation responses from replacing newer input.

[Slide 9]

Animations also need a reliable fallback. This code keeps a poster behind the video. If loading takes too long, it switches to the poster after two point five seconds. Users can also reduce motion.

These choices keep the interface usable. Next, we explain our companion.
Speaker 4: Virtual Companion and Synchronization — Slides 10–13, approximately 55 seconds

[Slide 10]

Our companion uses Canvas2D and WebP atlases. Its states follow user actions. Transparent windows need alpha-based hit regions, dragging, and panel placement.

[Slide 11]

The English browser companion and Electron app share this renderer. Frame bounds, lazy loading, visibility pause, and static fallback manage animation cost.

[Slide 12]

Users explicitly select a conversation. The server saves messages, sends an SSE notification, and clients reload the record.

[Slide 13]

This guard rejects stale responses. Our recorded cloud test completed two turns. Physical input checks still have limits.

The conversation keeps the same evidence across both interfaces. Thank you.