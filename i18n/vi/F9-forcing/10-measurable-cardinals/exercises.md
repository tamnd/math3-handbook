---
title: "Bài tập"
source: content/F9-forcing/10-measurable-cardinals/exercises.md
source_hash: "b051221f"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $\kappa$ là một bản số đo được, trừ khi có quy ước khác. Nếu $U$ là một siêu lọc không chính $\kappa$-đầy đủ trên $\kappa$, thì $j : \mathbf{V} \to M$ là phép nhúng ứng với $U$ như trong Mục 10.5.

::: exercise exr:msbl-principal {level=1}
Cho $S$ là một tập và $a \in S$. Chỉ ra rằng siêu lọc chính $U = \{A \subseteq S : a \in A\}$ là $\mu$-đầy đủ với mỗi bản số vô hạn $\mu$. Chỉ ra cả chiều ngược lại: một siêu lọc trên $S$ là $\mu$-đầy đủ với mỗi bản số vô hạn $\mu$ thì là siêu lọc chính.
:::

::: exercise exr:msbl-small-unions {level=1}
Cho $\mu$ là một bản số vô hạn và $U$ là một siêu lọc trên $S$. Chỉ ra rằng $U$ là $\mu$-đầy đủ khi và chỉ khi mỗi hợp của ít hơn $\mu$ tập có độ đo $0$ đều có độ đo $0$. Sau đó chỉ ra rằng nếu $U$ là $\mu$-đầy đủ và $S$ được cắt thành ít hơn $\mu$ phần, thì có đúng một phần là tập lớn.
:::

::: exercise exr:msbl-omega {level=1}
Chỉ ra rằng $\omega$ thỏa mãn định nghĩa của bản số đo được, trừ chữ “không đếm được”. Trong hai phần của chứng minh của @thm:msbl-inaccessible, những phần nào đúng với $\omega$? Có hay không một siêu lọc không chính trên $\omega$ sao cho mỗi hàm có $f(n) < n$ trên một tập lớn là hàm hằng trên một tập lớn?
:::

::: exercise exr:msbl-not-moved {level=1}
Cho $f : \kappa \to \omega_5$ là một hàm. Chỉ ra rằng $[f] = \beta$ với một $\beta < \omega_5$ nào đó. Các tập $j(\omega)$, $j(\omega_5)$ và $j(\{3, \omega\})$ là gì? Chỉ ra rằng $j(\kappa + \alpha) = j(\kappa) + \alpha$ với mỗi $\alpha < \kappa$.
:::

::: exercise exr:msbl-small-sets {level=2}
Cho $U$ là một siêu lọc không chính $\kappa$-đầy đủ trên một tập $S$. Chỉ ra rằng mỗi tập $A \subseteq S$ với $|A| < \kappa$ có độ đo $0$. Vậy nếu $|S| = \kappa$, thì mỗi tập lớn có $\kappa$ phần tử. Tìm một siêu lọc $U$ như vậy trên $S = \kappa^+$ với một tập lớn chỉ có $\kappa$ phần tử.
:::

::: exercise exr:msbl-club {level=2}
Cho $U$ là một siêu lọc chuẩn tắc trên $\kappa$, và cho $C \subseteq \kappa$ là một tập club. Chỉ ra rằng $C \in U$, lần đầu bằng hàm $\xi \mapsto \sup(C \cap \xi)$, rồi bằng $j(C)$.
:::

::: exercise exr:msbl-regular-cardinals {level=2}
Cho $U$ là một siêu lọc chuẩn tắc trên $\kappa$. Bằng các phương pháp của Mục 10.3, chỉ ra rằng $\{\alpha < \kappa : \alpha \text{ là một bản số chính quy}\} \in U$. Giả sử $\operatorname{cf} \alpha < \alpha$ trên một tập lớn. Chọn một hàm đồng cuối trong mỗi $\alpha$ như vậy, rồi dùng tính chuẩn tắc một lần cho $\operatorname{cf}$ và sau đó một lần cho mỗi vị trí của các hàm đồng cuối.
:::

::: exercise exr:msbl-gch {level=2}
Giả sử $2^\alpha = \alpha^+$ với mỗi bản số vô hạn $\alpha < \kappa$. Chỉ ra rằng $2^\kappa = \kappa^+$. Chỉ cần đẳng thức đúng trên một tập thuộc một siêu lọc chuẩn tắc nào đó là đủ.
:::

::: exercise exr:msbl-v-kappa {level=2}
Cho $U$ là một siêu lọc không chính $\kappa$-đầy đủ trên $\kappa$. Chỉ ra rằng $V_{\kappa + 1} \subseteq M$ và $V_{\kappa + 2} \not\subseteq M$.
:::

::: exercise exr:msbl-principal-ult {level=2}
Cho $U$ là siêu lọc chính trên $S$ gồm các tập chứa điểm $a$. Chỉ ra rằng phép co của $\operatorname{Ult}(\mathbf{V}, U)$ chuyển $[f]$ thành $f(a)$. Vậy $M = \mathbf{V}$ và $j$ là hàm đồng nhất.
:::

::: exercise exr:msbl-limits {level=2}
Chỉ ra rằng có $\kappa$ bản số không đạt tới được $\alpha < \kappa$ sao cho $\alpha$ là một giới hạn của các bản số không đạt tới được. Sau đó chỉ ra điều tương tự cho các bản số không đạt tới được là giới hạn của các bản số thuộc loại mới này.
:::

::: exercise exr:msbl-tree-property {level=2}
Cho $T$ là một cây có chiều cao $\kappa$ sao cho mỗi tầng khác rỗng và có ít hơn $\kappa$ đỉnh. Chỉ ra rằng $T$ có một nhánh gặp mỗi tầng. Vậy trên $\kappa$ không có cây nào thuộc loại mà Aronszajn đã tìm thấy trên $\omega_1$ (@thm:gchl-aronszajn).
:::

::: exercise exr:msbl-iterate {level=3}
Cho $U$ là một siêu lọc không chính $\kappa$-đầy đủ trên $\kappa$.

1. Chỉ ra rằng trong $M$, tập $j(U)$ là một siêu lọc không chính $j(\kappa)$-đầy đủ trên $j(\kappa)$. Cho $k : M \to N$ là phép nhúng mà $M$ định nghĩa từ $j(U)$. Điểm tới hạn của $k$ là gì?
2. Chỉ ra rằng $k(j(x)) = j(j(x))$ với mỗi tập $x$, và rằng thu hẹp $j \restriction M$ là một phép nhúng sơ cấp của $M$ vào $N$. Vậy $k$ và $j \restriction M$ là hai phép nhúng của $M$ vào $N$ có cùng giá trị tại mọi tập $j(x)$. Chỉ ra rằng chúng khác nhau.
3. Cho $U^2$ là họ mọi tập $X \subseteq \kappa \times \kappa$ với $\{\alpha : \{\beta : (\alpha, \beta) \in X\} \in U\} \in U$. Chỉ ra rằng $U^2$ là một siêu lọc không chính $\kappa$-đầy đủ, và phép nhúng ứng với nó là $k \circ j : \mathbf{V} \to N$.
:::

::: exercise exr:msbl-l-of-u {level=3}
Cho $U$ là một siêu lọc chuẩn tắc trên $\kappa$, và đặt $W = U \cap \mathbf{L}[U]$.

1. Vì sao $W$ thuộc $\mathbf{L}[U]$? Chỉ ra rằng phát biểu “$W$ là một siêu lọc chuẩn tắc trên $\kappa$” đúng trong $\mathbf{L}[U]$. Vậy $\kappa$ đo được trong đó.
2. Chỉ ra rằng $\mathbf{L}[U] = \mathbf{L}[W]$. Vậy $\mathbf{L}[U]$ thỏa mãn câu “$\mathbf{V} = \mathbf{L}[D]$ với một siêu lọc chuẩn tắc $D$ nào đó”.
:::

::: exercise exr:msbl-real-valued {level=3 source=ulam1930}
Cho $m : \mathcal{P}(S) \to [0, 1]$ có các tính chất từ 1 đến 3 của Mục 10.1, và giả sử $m$ không có nguyên tử nào.

1. Cho $m(A) > 0$ và $\varepsilon > 0$. Tìm một $B \subseteq A$ với $0 < m(B) < \varepsilon$.
2. Cho $m(A) > 0$. Tìm một $B \subseteq A$ với $m(B) = m(A) / 2$. Hãy gom từng bước các tập con rời nhau của $A$. Ở mỗi bước, lấy một tập có độ đo ít nhất bằng một nửa độ đo lớn nhất có thể đạt được.
3. Cắt $S$ thành hai nửa, rồi thành bốn phần tư, và cứ thế tiếp tục. Đánh số các phần bằng $0$ và $1$, và dùng các số này làm chữ số nhị phân để được một ánh xạ $\varphi : S \to [0, 1]$. Chỉ ra rằng $\nu(X) = m(\varphi^{-1}(X))$ là một độ đo trên mọi tập con của $[0, 1]$ sao cho $\nu(\{x\}) = 0$ với mỗi điểm $x$, và độ đo này mở rộng độ đo Lebesgue.
4. Chỉ ra rằng trên $\omega_1$ không có hàm nào có các tính chất từ 1 đến 3. Dùng các đơn ánh $f_\beta : \beta \to \omega$ với $\beta < \omega_1$ và các tập $A_{n, \xi} = \{\beta > \xi : f_\beta(\xi) = n\}$. Nếu có một độ đo như trong phần 3, thì suy ra điều gì về CH?
:::

::: exercise exr:msbl-kunen {level=4 source=kunen1971}
Bài tập này chứng minh @thm:msbl-kunen. Cho $j : \mathbf{V} \to \mathbf{V}$ là một phép nhúng sơ cấp không tầm thường. Đó là một lớp bất kỳ mà các tiên đề tách và thay thế đúng cho các công thức có nhắc đến $j$. Đặt $\kappa_0 = \operatorname{crit}(j)$, $\kappa_{n + 1} = j(\kappa_n)$ và $\lambda = \sup_n \kappa_n$.

1. Chỉ ra rằng $\lambda$ là một bản số, $j(\lambda) = \lambda$ và $j(\lambda^+) = \lambda^+$.
2. Đặt $S = \{\beta < \lambda^+ : \operatorname{cf} \beta = \omega\}$. Chỉ ra rằng $S$ là hợp rời của các tập dừng $S_\alpha$ với $\alpha < \kappa_0$. Dùng các đơn ánh $f_\beta : \beta \to \lambda$ và các tập $\{\beta \in S : \beta > \xi, \ f_\beta(\xi) = \eta\}$ với $\xi < \lambda^+$ và $\eta < \lambda$. Bạn có thể dùng việc giao của không quá $\lambda$ tập club trong $\lambda^+$ là một tập club.
3. Cho $(T_\alpha)_{\alpha < \kappa_1}$ là ảnh của dãy $(S_\alpha)_{\alpha < \kappa_0}$ qua $j$. Chỉ ra rằng các tập $T_\alpha$ là các tập dừng và cắt $S$ thành các phần rời nhau, và rằng $T_\alpha = j(S_\alpha)$ với $\alpha < \kappa_0$.
4. Chỉ ra rằng có một tập club $C \subseteq \lambda^+$ sao cho $j(\beta) = \beta$ với mỗi $\beta \in C \cap S$.
5. Xét một $\beta \in C \cap T_{\kappa_0}$ và tìm ra mâu thuẫn. Bạn đã dùng tiên đề chọn ở đâu, và đã dùng việc $j$ đi vào toàn bộ $\mathbf{V}$ ở đâu?
:::

::: exercise exr:msbl-sixty {level=2 compute=true}
Dùng gói `examples/F9/measurable`. Lấy 20 phép tô màu `Random(seed, 2)` với các giá trị khởi đầu $1, \dots, 20$ trên các cặp của `Points(60)`. Tập thuần nhất lớn nhất mà `Homogeneous` tìm thấy có bao nhiêu điểm, và `Bound` bảo đảm bao nhiêu điểm? So sánh với `Largest`, hàm tìm một tập thuần nhất có cỡ lớn nhất.
:::

::: exercise exr:msbl-lean {level=2 lean=true}
Phát biểu và chứng minh @prop:msbl-least trong Lean. Một siêu lọc đầy đủ đếm được là một `U : Ultrafilter α` với thể hiện `CountableInterFilter (U : Filter α)`. Chữ “nhỏ nhất” trở thành một giả thiết: nếu trên một kiểu có một siêu lọc không chính như vậy, thì kiểu đó có ít nhất `#α` phần tử. Kết luận là `CardinalInterFilter (U : Filter α) #α`.
:::

## Cùng trao đổi

- *Giải thích cho một người bạn.* Dùng @fig:msbl-scott để giải thích vì sao một bản số đo được mâu thuẫn với $\mathbf{V} = \mathbf{L}$. Đừng dùng từ “siêu lũy thừa”.
- Không thể chứng minh rằng các bản số lớn tồn tại, và ta cũng không thể chứng minh rằng chúng phi mâu thuẫn. Vì sao những người nghiên cứu các tập hợp tin vào chúng? Điều gì sẽ làm bạn đổi ý?
- *Dạy lại.* Một nhóm sáu người ngồi quanh bàn, và hai người bất kỳ trong nhóm hoặc quen nhau, hoặc không quen nhau. Tìm ba người đôi một quen nhau, hoặc ba người đôi một không quen nhau. Sau đó hỏi: nếu có $\kappa$ người, thì chứng minh đó cho ta điều gì?
- Dự án: sửa gói chương trình để nó nhìn trước vài bước rồi mới chọn một màu. Với 100 điểm, các tập mà nó tìm thấy tốt hơn bao nhiêu?
