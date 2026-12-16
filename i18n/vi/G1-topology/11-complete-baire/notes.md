---
title: Ghi chú
source: content/G1-topology/11-complete-baire/notes.md
source_hash: "78fc0e8d"
translator: agent
reviewed_by: ""
---

## Lịch sử

René Baire chứng minh định lý phạm trù trong $\mathbb{R}^n$ trong luận án năm 1899 của ông, và dùng nó để chỉ ra rằng giới hạn theo từng điểm của các hàm liên tục là liên tục tại các điểm của một tập trù mật [@baire1899]. Năm 1924 Paul Alexandroff chỉ ra rằng một tập con $G_\delta$ của một không gian mêtric khả li đầy đủ đồng phôi với một không gian mêtric đầy đủ [@alexandroff1924cr]. Felix Hausdorff chứng minh cùng kết quả đó trong cùng năm mà không cần tính khả li, bằng một mêtric thuộc loại được dùng trong @thm:cplt-open-subset [@hausdorff1924].

André Weil định nghĩa không gian đều trong một cuốn sách mỏng năm 1937 [@weil1937]. Trước đó, dãy Cauchy, tính liên tục đều và tính đầy đủ chỉ có nghĩa khi có một mêtric. Cái tên “không gian Ba Lan” tôn vinh các nhà tôpô học Ba Lan của những năm 1920 và 1930, trong số đó có Wacław Sierpiński và Kazimierz Kuratowski. Lech Maligranda và Małgorzata Terepeta truy nguồn gốc của nó về Roger Godement thuộc nhóm Bourbaki năm 1949, và lần xuất hiện đầu tiên trên giấy in về cuốn *Topologie générale* của Bourbaki năm 1958 [@maligranda2024].

## Đi tiếp từ đây

Lý thuyết tập mô tả nghiên cứu các tập con Borel và các tập con giải tích của không gian Ba Lan, và @thm:cplt-polish-image là công cụ đầu tiên của nó: một câu hỏi về mọi không gian Ba Lan thường quy về một câu hỏi về $\mathcal{N}$ và cây của nó [@kechris1995]. Lý thuyết xác suất làm việc với các độ đo trên không gian Ba Lan, nơi các phân phối có điều kiện hành xử tốt. Trong giải tích hàm, định lý Baire cho định lý ánh xạ mở và định lý đồ thị đóng cho các không gian Banach, vốn là các không gian mêtric đầy đủ. Cấu trúc đều của một nhóm tôpô cho bổ sung đầy đủ của nó; theo cách này, các số $p$-adic là bổ sung đầy đủ của $\mathbb{Q}$ đối với một cấu trúc đều không phải cấu trúc thông thường. Chương 12 dùng sự hội tụ đều trên các tập compact, tức là sự hội tụ theo một cấu trúc đều trên một không gian hàm.

## Sách khác

Munkres trình bày không gian mêtric đầy đủ và định lý Baire trong Chương 7 và 8 [@munkres2000]. Engelking trình bày các không gian khả mêtric đầy đủ trong Mục 4.3 và không gian đều trong Chương 8 [@engelking1989]. Kechris mở đầu cuốn sách về lý thuyết tập mô tả của ông bằng không gian Ba Lan, không gian $\mathcal{N}$ và các định lý của Mục 3 [@kechris1995]. Trong Mathlib, cấu trúc đều là lớp `UniformSpace`, bộ lọc các lân cận đều của nó là `uniformity`, một bộ lọc Cauchy là `Cauchy` và tính đầy đủ là `CompleteSpace`. Vậy một không gian mêtric đầy đủ trong Mathlib là đầy đủ đối với cấu trúc đều của nó. Không gian Ba Lan là `PolishSpace`, không gian Baire là `BaireSpace`, định lý của Mục 4 là `BaireSpace.of_t2Space_locallyCompactSpace`, và @thm:cplt-polish-image là `PolishSpace.exists_nat_nat_continuous_surjective` [@mathlib2026].
