---
title: "Ghi chú"
source: content/A10-homological-algebra/11-triangulated-categories/notes.md
source_hash: "77a45143"
translator: agent
reviewed_by: ""
---

## Lịch sử

Puppe đưa ra các tiên đề cho các tam giác khớp vào năm 1962, cho phạm trù đồng luân ổn định [@may1999, Section 20]. Luận án của Verdier dưới sự hướng dẫn của Grothendieck có tiên đề bát diện và thương $\mathcal{T}/\mathcal{N}$. Nó có từ năm 1967, và được in đầy đủ vào năm 1996 [@verdier1996]. Neeman [@neeman2001] nghiên cứu các phạm trù tam giác lớn.

## Đi tiếp từ đây

Chương 12 áp dụng @thm:tria-verdier-quotient cho các phức acyclic và thu được phạm trù dẫn xuất. Nó dựng giải thức cho các phức không bị chặn bằng các ống lồng. Chương 13 mở rộng các hàm tử lên thương, và @thm:tria-adjoint làm cho các cặp liên hợp của nó là tam giác.

Trong Mathlib [@mathlib2026], các tiên đề TR1 đến TR3 là `CategoryTheory.Pretriangulated`, và tiên đề bát diện được thêm vào trong `CategoryTheory.IsTriangulated`. Hai phép tính phân thức là `HasLeftCalculusOfFractions` và `HasRightCalculusOfFractions` trong không gian tên `CategoryTheory.MorphismProperty`. Phép tính thứ hai là @def:tria-calculus của chúng ta.

## Sách khác {#sec:tria-other-books}

Weibel [@weibel1994, Chapter 10] có cùng con đường đến phạm trù dẫn xuất, với dấu ngược lại của nón. Kashiwara và Schapira [@kashiwaraschapira2006, Chapters 7 and 10] trình bày địa phương hóa trước và tổng quát hơn. Trong cuốn sách của Neeman, tiên đề bát diện có một dạng khác: ta có thể chọn cách lấp trong TR3 sao cho nón của nó lại là phân biệt.
