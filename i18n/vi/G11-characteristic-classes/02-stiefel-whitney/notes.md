---
title: "Ghi chú"
source: content/G11-characteristic-classes/02-stiefel-whitney/notes.md
source_hash: "5e55c802"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong luận án năm 1935 dưới sự hướng dẫn của Hopf, Stiefel nghiên cứu các hệ gồm $m$ trường hướng trên một đa tạp đóng [@stiefel1935; @milnorstasheff1974, tr. v]. Ông đo vật cản đối với một hệ như thế bằng các lớp đồng điều, và các lớp này là đối ngẫu của các lớp của chương này. Ông cũng chứng tỏ rằng mỗi đa tạp đóng định hướng được có số chiều $3$ đều khả song. Cùng năm đó, Whitney định nghĩa các lớp $w_i$ của các phân thớ mặt cầu trên các phức, và khoảng năm 1940 ông tìm ra công thức tích cho một tổng [@milnorstasheff1974, Mục 4, tr. 38]. @thm:swhc-axioms gọi nó là công thức Whitney. Whitney cũng chứng minh rằng mỗi đa tạp trơn compact $n$ chiều với $n \geq 2$ dìm được vào $\mathbb{R}^{2n-1}$ [@milnorstasheff1974, Mục 4, tr. 50]. Với $n = 2^r$, các lớp chứng tỏ rằng cận này là tốt nhất, như trong @prop:swhc-immersion.

Stiefel [@milnorstasheff1974, Định lý 4.7, tr. 48] và Hopf [@hatcher2002, Định lý 3.21, tr. 223] đã chứng minh rằng số chiều của một đại số chia thực hữu hạn chiều là một lũy thừa của $2$. Chứng minh của @prop:swhc-division dùng các trường vectơ trên các không gian xạ ảnh. Chứng minh của Hatcher cho định lý của Hopf dùng các tích cup trong $H^*(\mathbb{R}P^{n-1} \times \mathbb{R}P^{n-1})$. Năm 1960, Adams chứng minh rằng một ánh xạ $S^{2n-1} \to S^n$ có bất biến Hopf bằng một chỉ tồn tại với $n = 1, 2, 4, 8$ [@adams1960, Định lý 1.1.1, tr. 20]. Vậy chỉ có các số chiều $1$, $2$, $4$ và $8$ xuất hiện [@hatcher2002, Mục 4.B, tr. 428]. Chương 10 chứng minh điều này bằng các phép toán Adams của K-lý thuyết.

Pontryagin đã chứng minh rằng các số Stiefel-Whitney của một biên đều bằng $0$, như trong @prop:swhc-boundary [@milnorstasheff1974, Định lý 4.9, tr. 52]. Năm 1954, Thom chứng minh mệnh đề đảo, và ông tính vành $\mathfrak{N}_*$ [@thom1954]. Dold dựng các đa tạp $P(m, n)$ của @exr:swhc-dold, và ông chứng tỏ rằng chúng cho các phần tử sinh của $\mathfrak{N}_*$ cả ở các số chiều lẻ [@dold1956]. Wall chứng tỏ rằng một đa tạp đóng có định hướng là biên của một đa tạp compact có định hướng khi và chỉ khi mọi số Stiefel-Whitney và mọi số Pontryagin của nó đều bằng $0$ [@milnorstasheff1974, Mục 18, tr. 217]. Vậy mỗi nhóm cobordism có định hướng là một tổng trực tiếp của các bản sao của $\mathbb{Z}/2$ và, ở các số chiều chia hết cho $4$, của $\mathbb{Z}$.

## Đi tiếp từ đây

Chương 3 dựng lớp Thom và lớp Euler của một phân thớ có định hướng, với dạng tương đối @prop:swhc-relative của định lý của Leray và Hirsch làm công cụ. Chương 4 chứng tỏ rằng lớp cao nhất $w_k$ là lớp Euler modulo $2$, và $w_n[M]$ là đặc trưng Euler của $M$ modulo $2$. Chương 5 lặp lại chương này cho các phân thớ phức. Ở đó không gian $P(E)$ của các đường thẳng phức, phân thớ đường $\ell_E$ và lớp $x_E$ định nghĩa các lớp Chern, và nguyên lý chẻ cho các nghiệm Chern. Chương 6 định nghĩa các lớp Pontryagin từ các lớp Chern của $E \otimes \mathbb{C}$. Chương 6 cũng tìm các cận cho phép dìm từ các lớp Pontryagin, như @prop:swhc-dual-classes làm ở đây. Chương 8 tính vành cobordism có định hướng sai khác xoắn bằng các số Pontryagin, và nó phát biểu định lý của Thom rằng các số của @def:swhc-numbers quyết định lớp trong $\mathfrak{N}_*$. Chương 10 chứng minh định lý của Adams về các đại số chia bằng K-lý thuyết.

Chương này bỏ qua các phép bình phương Steenrod. Với chúng, công thức Wu cho các lớp của một đa tạp đóng từ vành đối đồng điều của nó, và Chương 4 phát biểu công thức này. Vậy các lớp của một đa tạp đóng không thay đổi dưới một tương đương đồng luân, mặc dù phân thớ tiếp xúc có thể thay đổi. Milnor và Stasheff [@milnorstasheff1974] định nghĩa các lớp bằng các phép bình phương Steenrod và đẳng cấu Thom, và họ chứng minh công thức Wu.

Mathlib [@mathlib2026] không có đối đồng điều kỳ dị với tích cup của nó, nên nó không có các lớp Stiefel-Whitney và không có lớp cơ bản. Nó có phần đại số của chương này. Quy tắc Frobenius $(x + y)^{p^n} = x^{p^n} + y^{p^n}$ trong một vành giao hoán có đặc số nguyên tố $p$ là `add_pow_char_pow`, và lời giải của @exr:swhc-lean dùng nó. Các đa thức đối xứng sơ cấp là `MvPolynomial.esymm`, và `MvPolynomial.esymmAlgEquiv` phát biểu @lem:swhc-symmetric cho một vành giao hoán.

## Sách khác

Hatcher [@hatcher2017, Mục 3.1, tr. 79] định nghĩa các lớp theo con đường của chương này, với định lý của Leray và Hirsch cho phân thớ các không gian xạ ảnh. Ông tính đối đồng điều của đa tạp Grassmann trong Định lý 3.9 của ông. Mệnh đề 3.10 của ông chứng tỏ rằng $w_1$ là một đồng cấu trên các phân thớ đường. Mệnh đề 3.11 của ông chứng tỏ rằng một phân thớ định hướng được khi và chỉ khi $w_1 = 0$ [@hatcher2017, Mệnh đề 3.11, tr. 87]. Milnor và Stasheff [@milnorstasheff1974] phát biểu các lớp bằng bốn tiên đề, như trong @thm:swhc-axioms. Sách của họ tính các lớp của các không gian xạ ảnh và của các đa tạp Grassmann, và nó trình bày các số Stiefel-Whitney và định lý của Thom.
