---
title: Ghi chú
source: content/F14-monoidal-categories/07-enriched-categories/notes.md
source_hash: "133546c8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1963, trong các bài giảng được in năm 1965, Mac Lane kêu gọi nghiên cứu các phạm trù làm giàu. Linton và Kelly có những nỗ lực ban đầu, Bénabou đi xa hơn, và năm 1966, Eilenberg và Kelly công bố một bài báo dài với các khái niệm cơ bản và phép đổi cơ sở [@eilenbergkelly1966]. Đây là lời kể của Kelly trong phần mở đầu cuốn sách của ông [@kelly1982].

Năm 2002, Lawvere viết rằng ông nhận ra sự tương tự giữa bất đẳng thức tam giác và phép hợp thành vào năm 1967, trong một bài giảng của Swan. Bài báo năm 1973 của ông có các không gian mêtric dưới dạng phạm trù làm giàu và có tính đầy đủ qua các cặp liên hợp [@lawvere1973].

Các giới hạn có trọng được tìm ra một cách độc lập bởi Street, bởi Auderset, và bởi Borceux cùng Kelly [@kelly1982]. Cuốn sách của Kelly gọi chúng là "indexed limits".

## Đi tiếp từ đây

Chương 8 viết vật các phép biến đổi dưới dạng một mút. Mục 8.6 của chương đó có chứng minh cho các tập hợp, phần đi cùng với @sec:enrc-cauchy. Các quyển sau về các tập đơn hình và về các phạm trù dẫn xuất dùng các phạm trù làm giàu trên các tập đơn hình và trên các phức.

## Mathlib

Mathlib [@mathlib2026] có các phạm trù làm giàu trên một phạm trù monoidal là `EnrichedCategory`, các hàm tử là `EnrichedFunctor`, phép đổi cơ sở là `TransportEnrichment`, phạm trù nền là `ForgetEnrichment`, và các phạm trù đóng là `MonoidalClosed`. Một phạm trù đã có sẵn các cấu xạ và đồng thời được làm giàu là một `EnrichedOrdinaryCategory`. Các giới hạn có trọng chỉ có cho các phạm trù thông thường, là `HasWeightedLimit`.

## Sách khác

[@kelly1982, Chapters 1 to 3] là tài liệu trình bày chuẩn. [@riehl2016] có trường hợp các tập hợp với nhiều ví dụ. [@lawvere1973] ngắn gọn và có thể đọc sau chương này.
