---
title: Các định lý mêtric hóa
source: content/G1-topology/10-metrization/index.md
source_hash: "d2c7a669"
translator: agent
reviewed_by: ""
---

Một mêtric cho một tôpô: các tập mở là các hợp của các quả cầu mở. Chương này đặt câu hỏi ngược lại. Cho một không gian tôpô, có một mêtric nào mà các quả cầu của nó cho đúng tôpô ấy không? Khi đó các tập mở phải mang mọi dấu hiệu của một mêtric. Mỗi điểm có một cơ sở lân cận đếm được gồm các quả cầu lồng nhau, như trong @fig:metz-opening, và các tập đóng rời nhau có các lân cận rời nhau.

::: figure fig:metz-opening {fig=g1-metz-opening width=0.9}
(a) Trong một không gian mêtric, các quả cầu $B(x, 2^{-n})$ tạo thành một cơ sở lân cận đếm được tại $x$, và mỗi tập mở $U$ chứa $x$ chứa một trong các quả cầu đó. (b) Đường thẳng Sorgenfrey có cơ sở đếm được $[x, x + 2^{-n})$ tại mỗi điểm, nhưng tôpô của nó không đến từ mêtric nào.
:::

Mục 1 liệt kê các tính chất mà một không gian khả mêtric phải có, và chỉ ra các không gian không có chúng. Mục 2 chứng minh định lý Urysohn: một không gian chính quy thỏa tiên đề đếm được thứ hai là khả mêtric. Mục 3 bàn về tích. Các Mục 4 và 5 vượt ra ngoài các cơ sở đếm được. Chúng đưa vào các họ hữu hạn địa phương và các không gian paracompact, chứng minh định lý của A. H. Stone rằng các không gian mêtric là paracompact, và phát biểu định lý Nagata-Smirnov, định lý đặc trưng hóa các không gian khả mêtric.

## Mục tiêu

Sau chương này bạn có thể:

- nói một không gian khả mêtric có những tính chất nào, và dùng chúng để chỉ ra rằng một không gian không khả mêtric;
- chứng minh định lý mêtric hóa Urysohn bằng một phép nhúng vào khối lập phương $[0, 1]^{\mathbb{N}}$;
- viết một mêtric cho một tích đếm được các không gian mêtric, và chỉ ra rằng một tích không đếm được thì không khả mêtric;
- chứng minh rằng một không gian Hausdorff paracompact là chuẩn tắc, và một không gian mêtric là paracompact;
- phát biểu các định lý mêtric hóa Nagata-Smirnov, Bing và Smirnov, và dùng đường thẳng dài để chỉ ra tại sao tính paracompact là cần thiết.

## Kiến thức cần có

Từ N3, bạn cần không gian mêtric, tính compact trong không gian mêtric và khối lập phương Hilbert (@thm:cpt-sequential-equivalence, @def:cpt-hilbert-cube). Từ Chương 6, bạn cần các tiên đề đếm được và các tiên đề tách (@def:sax-first-countable, @def:sax-second-countable, @def:sax-regular, @def:sax-normal, @thm:sax-second-countable, @thm:sax-lindelof-normal, @thm:sax-metric-normal). Từ các Chương 7 và 9, bạn cần bổ đề Urysohn, phép nhúng vào một khối lập phương và định lý Tychonoff (@thm:ury-urysohn, @thm:ury-cube-embedding, @thm:tych-tychonoff).
