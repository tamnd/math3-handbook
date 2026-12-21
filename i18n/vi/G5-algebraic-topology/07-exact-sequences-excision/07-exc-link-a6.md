---
title: "Liên kết: môđun và bổ đề con rắn"
source: content/G5-algebraic-topology/07-exact-sequences-excision/07-exc-link-a6.md
source_hash: "e2061e18"
translator: agent
reviewed_by: ""
---

A6 chứng minh dãy khớp dài cho các phức môđun từ một bổ đề duy nhất về một biểu đồ. Mục này so sánh chứng minh đó với phép săn phần tử của Mục 7.2. Các chương sau không phụ thuộc vào mục này.

## Bổ đề con rắn và dãy khớp dài {#sec:exc-link-snake link=A6}

Bổ đề con rắn của A6 (@thm:exsq-snake) xét một ánh xạ giữa hai hàng khớp gồm ba môđun, và nối các hạt nhân và các đối hạt nhân của các ánh xạ dọc thành một dãy khớp sáu hạng tử. Ánh xạ mới $\delta \colon \ker c \to \operatorname{coker} a$ được dựng qua cùng bốn bước như ánh xạ $\partial$ của @eq:exc-connecting: nâng lên, đẩy xuống, kéo ngược về và lấy lớp.

Sau đó A6 suy ra dãy khớp dài cho một dãy khớp ngắn $0 \to A \to B \to C \to 0$ các phức môđun (@thm:exsq-long-exact). Ở bậc $k$, nó áp dụng bổ đề con rắn cho các hàng
$$ A_k / \operatorname{im} \partial \to B_k / \operatorname{im} \partial \to C_k / \operatorname{im} \partial \to 0 , \qquad 0 \to Z_{k-1}(A) \to Z_{k-1}(B) \to Z_{k-1}(C) , $$
với các ánh xạ cảm sinh bởi $\partial$ làm các ánh xạ dọc. Hạt nhân của các ánh xạ này là các nhóm $H_k$, và đối hạt nhân là các nhóm $H_{k-1}$. Vậy sáu hạng tử của con rắn là hai khối của dãy khớp dài, và $\delta$ là ánh xạ nối. Với $R = \mathbb{Z}$, các môđun là các nhóm abel, và đây là @thm:exc-long-exact. Hai chứng minh kiểm tra cùng các đẳng thức. A6 gói phép săn phần tử vào một bổ đề, còn Mục 7.2 làm nó trên các phức.

Dạng A6 có hai công dụng ở đây. Thứ nhất, không có gì trong chương này dùng nhiều hơn cấu trúc môđun của các xích. Các xích kỳ dị với hệ số trong một vành $R$, tức là các $R$-môđun tự do trên các đơn hình kỳ dị, có đồng điều $H_n(X; R)$. Các dãy khớp dài, định lý cắt bỏ và dãy Mayer-Vietoris đúng cho chúng với cùng các chứng minh. Với $R = \mathbb{Q}$, đây là các không gian vectơ của @eq:exc-mv-ranks. Thứ hai, bổ đề con rắn cho trực tiếp bổ đề năm ngắn, cho một ánh xạ giữa hai dãy khớp ngắn. Bổ đề năm đầy đủ cần một bước quy về trường hợp đó. Bổ đề con rắn cũng là dạng mà Mathlib dùng. Ở đó bổ đề con rắn là `ShortComplex.SnakeInput.snake_lemma`, và dãy khớp dài được dựng từ nó trong `HomologicalComplex.HomologySequence`.
