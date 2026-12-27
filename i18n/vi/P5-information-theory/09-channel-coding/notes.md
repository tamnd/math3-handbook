---
title: "Ghi chú"
source: content/P5-information-theory/09-channel-coding/notes.md
source_hash: "c63f6d8f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Claude Shannon phát biểu định lý này vào năm 1948 cho các kênh có nhiễu [@shannon1948]. Ông lấy trung bình của sai số theo cách chọn ngẫu nhiên các từ mã. Rồi ông nhận xét rằng một trung bình nhỏ hơn $\varepsilon$ buộc ít nhất một số của tập phải nhỏ hơn $\varepsilon$. Ông cũng nói thẳng rằng chứng minh của ông chỉ ra sự tồn tại của các mã tốt mà không xây dựng chúng. Ông trở lại chủ đề này trong một bài báo năm 1957 [@shannon1957].

A. Feinstein công bố một chứng minh khác vào năm 1954 [@feinstein1954]. Yury Polyanskiy và Yihong Wu nhắc đến ông là tác giả của cách chọn tham lam trong @exr:ccth-feinstein, cách này kiểm soát sai số lớn nhất [@polyanskiywu2025]. Hai ông nhắc đến Peter Elias về các mã ngẫu nhiên $uG$. Một báo cáo của Elias năm 1957 nói về các bộ giải mã trả lời bằng một danh sách ngắn [@elias1957].

Chứng minh ngắn của Robert Gallager xuất hiện năm 1965 [@gallager1965]. Shannon, Gallager và Elwyn Berlekamp nghiên cứu các cận dưới cho sai số trong hai bài báo năm 1967 [@shannongallagerberlekamp1967].

Volker Strassen tìm ra số hạng có $\sqrt n$, trong một bài báo bằng tiếng Đức. Masahito Hayashi đưa ra một chứng minh đơn giản hơn và nhiều trường hợp hơn vào năm 2009 [@hayashi2009]. Năm 2010, Polyanskiy, H. Vincent Poor và Sergio Verdú chứng minh cận của @thm:ccth-one-shot và so sánh cận này với các phép tính chính xác cho các từ ngắn [@polyanskiy2010].

Erdal Arıkan tìm ra sự phân cực kênh [@arikan2009], và cùng với Emre Telatar, ông chỉ ra sai số giảm nhanh đến mức nào [@arikantelatar2009]. Năm 2023, Emmanuel Abbe và Colin Sandon công bố một chứng minh rằng các mã Reed-Muller, được biết đến từ năm 1954, đạt tới dung lượng của các kênh đối xứng có hai đầu vào [@abbesandon2023].

## Đi tiếp từ đây

Chương 10 có các kênh với đầu vào là số thực, một cận cho công suất và nhiễu Gauss. Định lý mã hóa của chương đó dùng @cor:ccth-real-output. Chương 11 hỏi về tốc độ khi một số sai số được cho phép. Chương 12 có nhiều bên gửi hoặc nhiều bên nhận, với các bộ ba từ điển hình như trong @rem:ccth-many. P19 (Lý thuyết mã hiện đại) trình bày các mã phân cực cho các kênh khác và các mã nhanh khác.

## Sách khác

Cover và Thomas trình bày định lý mã hóa và sự tách trong Chương 7 [@coverthomas2006]. Polyanskiy và Wu trình bày các cận cho một lần dùng trong Chương 18, dung lượng trong Chương 19, các số mũ của sai số và độ phân tán trong Chương 22, và các nguồn có mất mát trong Chương 26 [@polyanskiywu2025].

## Lean

Mathlib có các công cụ cho những phép tính ngắn, chẳng hạn `StrictConcaveOn` và `Real.sqrt` [@mathlib2026]. Chúng tôi không tìm thấy ở đó định lý mã hóa, mật độ thông tin và các mã phân cực. @exr:ccth-lean-step chứng minh bất đẳng thức đứng sau @eq:ccth-polar-mean.
