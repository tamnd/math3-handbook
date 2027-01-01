---
title: Ghi chú
source: content/G10-homotopy-theory/01-higher-homotopy-groups/notes.md
source_hash: "5ed0ce21"
translator: agent
reviewed_by: ""
---

## Lịch sử

Heinz Hopf (1894 đến 1971) công bố một bài báo về các ánh xạ từ mặt cầu 3 chiều lên mặt cầu 2 chiều vào năm 1931 [@hopf1931]. Tiểu sử MacTutor nói rằng Hopf đã định nghĩa cái mà ngày nay gọi là bất biến Hopf trong năm này [@oconnor2000ho]. Ánh xạ $\eta$ của @sec:hhgp-opening mang tên ông. @sec:hhgp-whitehead-product định nghĩa bất biến này bằng các tích cup, như G5 làm.

Witold Hurewicz (1904 đến 1956) định nghĩa các nhóm đồng luân ở mọi chiều vào năm 1935 [@hurewicz1935]. Tiểu sử MacTutor nêu các nhóm đồng luân bậc cao của các năm 1935 và 1936 là công trình mà ông được nhớ đến nhiều nhất [@oconnor2014hu]. Sách của Hatcher [@hatcher2002, Section 4.1] cho các định nghĩa của @sec:hhgp-groups đến @sec:hhgp-relative. Sách có Proposition 4.1 cho các phép phủ, Proposition 4.2 cho các tích, Theorem 4.3 cho dãy khớp của một cặp và Example 4.4 cho nón của @ex:hhgp-cone.

Eckmann và Hilton nghiên cứu các tích và đối tích trên các vật của một phạm trù vào năm 1962 [@eckmannhilton1962], và lập luận của @lem:hhgp-eckmann-hilton mang tên họ. Mục 4.H của Hatcher gọi nguyên lý đảo ngược mọi mũi tên trong một phép dựng là đối ngẫu Eckmann-Hilton [@hatcher2002, Section 4.H]. Theo nguyên lý đó, không gian vòng và phép treo rút gọn là đối ngẫu của nhau, như trong @thm:hhgp-suspension-loop.

Năm 1960, Adams chứng minh rằng một ánh xạ $S^{2n-1} \to S^n$ có bất biến Hopf bằng một chỉ tồn tại với $n = 2, 4, 8$ [@adams1960]. Hatcher phát biểu định lý này và các hệ quả của nó, chẳng hạn $S^n$ là một H-không gian chỉ với $n = 0, 1, 3, 7$, và dẫn đến một cuốn sách khác cho phần chứng minh [@hatcher2002, Section 4.B]. Tập sách này cũng không chứng minh định lý đó. Các mặt cầu $S^1$, $S^3$ và $S^7$ của @exr:hhgp-whitehead-odd là các trường hợp mà định lý cho phép.

## Đi tiếp từ đây

Chương 2 xây dựng các thớ hóa và dãy khớp dài các nhóm đồng luân của chúng. Các nhóm tương đối của @sec:hhgp-relative là công cụ ở đó, và ánh xạ Hopf trở thành một phân thớ với thớ $S^1$. Nó cho $\pi_n(S^3) \cong \pi_n(S^2)$ với $n \ge 3$. Chương 3 chứng minh các định lý của Whitehead, Hurewicz và Freudenthal. Chương đó chỉ ra rằng bậc là một đẳng cấu $\pi_n(S^n) \to \mathbb{Z}$, nên đồng cấu của @prop:hhgp-spheres cũng đơn ánh, và rằng ánh xạ của @ex:hhgp-wedge-pi2 là một đẳng cấu. Cùng với Chương 2, nó cũng chỉ ra rằng bất biến Hopf là một đẳng cấu $\pi_3(S^2) \to \mathbb{Z}$, sao cho $[\iota_2, \iota_2] = \pm 2 \eta$. Chương 7 dùng các toán tử bình phương Steenrod để chỉ ra rằng một ánh xạ có bất biến Hopf bằng một đòi hỏi $n$ là một lũy thừa của $2$. Chương 8 tính các nhóm $\pi_{n+k}(S^n)$ đầu tiên sau các nhóm này.

Tập F11 về lý thuyết kiểu đồng luân định nghĩa các nhóm đồng luân của một kiểu là các phép cắt cụt tập hợp của các kiểu vòng lặp lại của nó, và nó định nghĩa các H-không gian của các kiểu. Các chứng minh ở đó là tổng hợp, còn các chứng minh của chương này dùng các điểm và các ánh xạ từ hình lập phương.

Trong Mathlib [@mathlib2026], các ánh xạ từ một hình lập phương $I^N$ gửi biên thành $x$ là `GenLoop`, với ký hiệu `Ω^ N X x`. Nhóm đồng luân là `HomotopyGroup N X x`, và `HomotopyGroup.Pi n X x` là trường hợp của hình lập phương $I^n$, với ký hiệu `π_ n X x`. Luật nhóm là instance `HomotopyGroup.group`, và `HomotopyGroup.commGroup` chứng minh rằng nhóm là abel với $n \ge 2$ bằng `EckmannHilton.commGroup`, tức là @lem:hhgp-eckmann-hilton. Tổng dọc theo tọa độ thứ $i$ là `GenLoop.transAt`, và `HomotopyGroup.pi1EquivFundamentalGroup` so sánh $\pi_1$ với nhóm cơ bản. Không gian vòng là `LoopSpace X x`, kiểu các đường từ $x$ đến $x$. Lớp `HSpace` là @def:hhgp-h-space, và Mathlib cho các instance với các nhóm tôpô (`IsTopologicalGroup.hSpace`) và với các vòng tại một điểm. Chúng tôi không tìm thấy nhóm đồng luân tương đối, tích smash của các không gian, tích Whitehead hay bất biến Hopf nào trong Mathlib.

## Sách khác

Hatcher [@hatcher2002, Section 4.1] là trình bày gần nhất với Mục 1.2 đến Mục 1.5. Mục 4.A của sách đó bàn về phép đổi điểm gốc và các lớp tự do và các lớp bảo toàn điểm gốc, như trong @sec:hhgp-basepoint và @sec:hhgp-h-spaces. Mục 4.B của sách đó chứng minh rằng bất biến Hopf là một đồng cấu (Proposition 4B.1) và tìm hạng tử trực tiếp $\mathbb{Z}$ của @cor:hhgp-z-summand (Corollary 4B.2). Example 4.52 của sách đó tính $\pi_3$ của một tổng nêm các mặt cầu 2 chiều, rồi định nghĩa tích Whitehead bằng ánh xạ dán của ô cao nhất của $S^k \times S^l$, như @sec:hhgp-whitehead-product làm.
