---
title: "Ghi chú"
source: content/G14-cohomology-of-schemes/05-serre-duality/notes.md
source_hash: "c1cca00a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1955, Serre công bố định lý đối ngẫu của ông cho các phân thớ vectơ chỉnh hình trên các đa tạp phức [@serre1955b]. Cùng năm đó, ông mở rộng một phần của định lý này cho các đa tạp đại số trên một trường đóng đại số bất kỳ [@serre1955]. Để làm việc đó, ông nghiên cứu các nhóm $H^q(X, \mathcal{F}(m))$ khi $m \to -\infty$ (No. 75 và 76).

Grothendieck tìm ra các định lý của ông trong các mùa đông 1955 và 1956, và ông trình bày chúng tại Séminaire Bourbaki vào tháng 5 năm 1957 [@grothendieck1958]. Bài nói bắt đầu với các bó $\operatorname{Ext}$ và dãy phổ của chúng. No. 5 có đối ngẫu cho các đa tạp xạ ảnh không kỳ dị, và No. 6 xét các đa tạp có kỳ dị nhờ các bó $\mathcal{E}xt^i(\mathcal{O}_X, \omega_P)$ trên một không gian xạ ảnh $P$. Định lý 3 bis ở đó so sánh tính đối ngẫu ở một số bậc với sự triệt tiêu của $H^i(X, \mathcal{O}_X(-m))$ với $m$ đủ lớn. Vậy @thm:sdua-duality bắt nguồn từ bài nói này. Bài nói có nêu tên điều kiện của Cohen và Macaulay đối với các vành địa phương, và nêu các giao đầy đủ địa phương làm ví dụ.

Về đối ngẫu tương đối, tức là đối ngẫu cho một cấu xạ, dự án Stacks nêu cuốn sách *Residues and Duality* của Hartshorne [@hartshorne1966] làm tài liệu tham khảo [@stacksproject2026, Tag 0DWF]. Cuốn sách của Altman và Kleiman có nhan đề *Introduction to Grothendieck Duality Theory* [@altmankleiman1970].

@cor:sdua-enriques-severi mang tên của một bổ đề của Enriques và Severi. Một bài báo của Zariski năm 1952 có nhan đề *Complete linear systems on normal varieties and a generalization of a lemma of Enriques-Severi* [@zariski1952].

Năm 1968, Tate chứng minh định lý thặng dư bằng một vết của các giao hoán tử [@tate1968]. Các chứng minh của ông không phụ thuộc vào đặc số, và ông suy ra rằng tổng các thặng dư bằng $0$ từ tính hữu hạn của $H^0(C, \mathcal{O}_C)$ và $H^1(C, \mathcal{O}_C)$. Chứng minh của ta đi theo một con đường khác. Nó đi qua đường thẳng xạ ảnh và một phép kiểm tra với các hệ số nguyên.

Tính đối ngẫu trong @exr:sdua-linkage có gốc rễ lâu đời hơn. Migliore và Nagel viết trong các ghi chép của họ rằng gốc rễ của sự liên kết đã có từ hơn một thế kỷ, và dạng hiện đại của nó bắt đầu với Peskine và Szpiro năm 1974 [@migliorenagel2002].

## Đi tiếp từ đây

Chương 6 dùng đối ngẫu cho các đường cong: @cor:sdua-smooth biến $H^1$ của một phân thớ đường thành các lát cắt của một phân thớ đường khác, và điều này cho ta định lý Riemann-Roch. Chương 7 dùng đối ngẫu cho các mặt, và dùng @cor:sdua-connected cho các đường cong trên các mặt đó.

Hai cuốn sách khác xét phía phức. G6 nghiên cứu các đường cong trên $\mathbb{C}$ như các mặt Riemann. N15, trong Chương 10 của nó, tìm đối đồng điều của $\mathcal{O}$ trên một đa tạp phức từ các dạng vi phân.

Một môđun hữu hạn sinh $M \neq 0$ trên một vành địa phương Noether $A$ là *Cohen-Macaulay cực đại* nếu có một dãy có độ dài $\dim A$ chính quy trên $M$. Một bản thảo ngày 23 tháng 9 năm 2026 tuyên bố rằng có một miền nguyên địa phương đầy đủ, chuẩn tắc, có số chiều $3$ mà không có môđun nào như vậy, và bản thảo này chưa được bình duyệt [@openai2026smallcm].

Mathlib [@mathlib2026] có các dãy chính quy, `RingTheory.Sequence.IsRegular`. Mathlib cũng có định lý Rees, `ModuleCat.exists_isRegular_tfae`, trong đó chứa phần 1 của @lem:sdua-depth. Trong phiên bản tháng 11 năm 2026, ta không tìm thấy các vành Cohen-Macaulay, các bó $\operatorname{Ext}$ hay các bó đối ngẫu hóa ở đó.

## Sách khác

Cuốn sách của Vakil [@vakil2025] gần với chương này. Trong bản thảo ngày 21 tháng 10 năm 2025 của cuốn sách, Chương 26 trình bày độ sâu và các vành Cohen-Macaulay, còn Chương 29 chứng minh tính đối ngẫu cho các lược đồ xạ ảnh bằng các nhóm $\operatorname{Ext}$ và các bó $\operatorname{Ext}$. Về các kết quả khác về vành Cohen-Macaulay, cuốn sách này chỉ dẫn bạn đọc đến sách của Eisenbud [@eisenbud1995]. Dự án Stacks [@stacksproject2026] xây dựng lý thuyết cho các phức trước và suy ra bó $\omega^\circ_X$ từ đó. Hai cuốn sách cũ hơn là *Algebraic Geometry* của Hartshorne [@hartshorne1977] và *Algèbre locale* của Serre [@serre1965].
