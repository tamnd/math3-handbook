---
title: Họ chuẩn tắc và tập Fatou
source: content/N10-dynamical-systems/13-julia-sets/07-jul-link-n5.md
source_hash: "0caa0376"
translator: agent
reviewed_by: ""
---

## Họ chuẩn tắc và tập Fatou {#sec:jul-normal link=N5}

Mục này dùng giải tích phức của N5 để chứng minh những gì các mục trước đã phát biểu: định lý của Fatou về các chu trình hút (@rem:jul-one-cycle), và tính trù mật của các quỹ đạo ngược. Công cụ là họ chuẩn tắc của N5, Chương 10. Ở đó một họ các hàm chỉnh hình trên một tập mở $U$ là chuẩn tắc nếu mọi dãy trong họ có một dãy con hội tụ đều trên các tập con compact của $U$. Với các phép lặp, ta cũng cho phép hội tụ tới $\infty$: một dãy $g_k$ hội tụ đều địa phương tới $\infty$ nếu $\min_B |g_k| \to \infty$ với mọi tập compact $B \subseteq U$. Với nghĩa mở rộng này, **tập Fatou** $F_c$ của $f_c$ là tập các $z$ có một lân cận mở trên đó các phép lặp $f^n$, $n \ge 1$, lập thành một họ chuẩn tắc.

::: proposition prop:jul-fatou (Tập Fatou và tập Julia)
$F_c = \mathbb{C} \setminus J_c$.
:::

::: proof
Cho $z \in A(\infty)$, và gọi $B$ là một đĩa đóng tâm $z$ nằm trong tập mở $A(\infty)$. Mỗi điểm của $B$ có một lân cận mở nằm ngoài $D_R$ sau một số bước cố định. Hữu hạn lân cận như vậy phủ $B$, nên một $f^N$ nào đó đưa $B$ ra ngoài $D_R$, và theo @thm:jul-escape, $f^n \to \infty$ đều trên $B$. Cho $z \in \operatorname{int} K_c$, với một đĩa mở $U \subseteq K_c$ chứa nó. Khi đó $|f^n| \le R$ trên $U$ với mọi $n$, và định lý Montel của N5, Chương 10 cho thấy họ này chuẩn tắc. Cuối cùng cho $z \in J_c$ và $U$ là một đĩa mở bất kỳ tâm $z$. Một dãy con $f^{n_k}$ không thể dần tới $\infty$ trên $U$, vì $|f^{n_k}(z)| \le R$. Nó cũng không thể dần tới một hàm hữu hạn, vì $U$ chứa một điểm của $A(\infty)$, nơi $f^{n_k} \to \infty$. Vậy $z \notin F_c$.
:::

Mệnh đề này biến một phát biểu về các quỹ đạo thành một phát biểu về các họ ánh xạ. Trên tập Fatou, các quỹ đạo gần nhau ở lại gần nhau một cách đều, sai khác các giới hạn được cho phép. Trên $J_c$, không có dãy con nào của các phép lặp hội tụ, dù đĩa nhỏ đến đâu. Đây là dạng phức của sự phụ thuộc nhạy cảm, và đó là cách Fatou và Julia lần đầu định nghĩa hai tập này. Trong N41, định nghĩa bằng họ chuẩn tắc là định nghĩa được mang sang cho các ánh xạ hữu tỉ, với chúng không có điểm $\infty$ nào đóng vai trò của $A(\infty)$.

## Quỹ đạo ngược và điểm cô lập

Định lý Montel mạnh hơn nói rằng một họ các hàm chỉnh hình trên $U$ cùng bỏ qua hai giá trị của $\mathbb{C}$ là chuẩn tắc theo nghĩa mở rộng [@milnor2006]. N5 chỉ chứng minh trường hợp bị chặn, nên ta lấy kết quả này từ Milnor. Cho $U$ mở với $U \cap J_c$ khác rỗng. Theo @prop:jul-fatou, các phép lặp không chuẩn tắc trên $U$, nên hợp của các tập $f^n(U)$, $n \ge 1$, bỏ sót nhiều nhất một điểm $a$. Nếu $a$ bị bỏ sót thì mọi nghịch ảnh của $a$ cũng vậy, nên $f^{-1}(a) = \{a\}$, và điều này buộc $a = c = 0$. Nhưng $0 \notin J_0$. Vậy mọi $w \in J_c$ đều là $f^n(u)$ với một $u \in U$ và $n \ge 1$ nào đó, và $u \in J_c$ theo @thm:jul-invariant. Quỹ đạo ngược của $w$ gặp mọi tập mở có gặp $J_c$, đó là sự kiện 2 của @sec:jul-properties.

Với sự kiện 1, cho $z_0 \in J_c$ và $U$ là một đĩa mở quanh nó. Chọn $w \in J_c$ với $f^n(z_0) \ne w$ với mọi $n \ge 1$. Nếu $z_0$ không tuần hoàn, lấy $w = z_0$. Nếu $z_0$ tuần hoàn thì $z_0 \ne c$, vì nếu không thì $0$ sẽ nằm trên chu trình của nó, và chu trình đó khi ấy sẽ siêu hút và nằm ngoài $J_c$. Vậy $z_0$ có hai nghịch ảnh, một nghịch ảnh nằm trên chu trình của nó, và ta lấy $w$ là nghịch ảnh kia. Quỹ đạo của nó chạy vào chu trình, nên nó không tuần hoàn, và không có $f^n(z_0)$ nào bằng $w$. Theo đoạn trước, $w = f^n(u)$ với $u \in U \cap J_c$ và $n \ge 1$, và $u \ne z_0$ theo cách chọn $w$. Vậy $z_0$ không là điểm cô lập của $J_c$.

## Một chu trình hút

::: proposition prop:jul-one-cycle (Fatou)
Nếu $f_c$ có một chu trình hút thì quỹ đạo của $0$ dần tới chu trình đó.
:::

::: proof
Ta xét một điểm bất động hút $z^*$ với nhân tử $\lambda$. Nếu $\lambda = 0$ thì $z^* = 0$. Cho $0 < |\lambda| < 1$, và gọi $A$ là thành phần của miền hút chứa $z^*$, tức miền hút trực tiếp. Khi đó $f(A) \subseteq A$, vì $f(A)$ liên thông, chứa $z^*$ và nằm trong miền hút. Nếu $\gamma$ là một đường cong đóng trong $A$ thì $f^n \to z^*$ đều trên $\gamma$, và nguyên lý môđun cực đại (N5, Chương 4) áp dụng cho $f^n - z^*$ cho kết quả tương tự trên miền được bao bởi $\gamma$. Vậy $A$ không có lỗ. Giả sử quỹ đạo của $0$ không dần tới $z^*$. Khi đó $c \notin A$, nên $z \mapsto z - c$ không có không điểm trên $A$, và nó có một căn bậc hai chỉnh hình trên $A$ (N5, Chương 3). Với dấu thích hợp, điều này cho một hàm $\varphi$ trên $A$ với $\varphi(z)^2 + c = z$ và $\varphi(z^*) = z^*$. Như trên, $\varphi(A) \subseteq A$. Khi đó $\varphi^n$ đưa một đĩa bán kính $r$ tâm $z^*$ vào $D_R$, trong khi $(\varphi^n)'(z^*) = \lambda^{-n}$. Các ước lượng Cauchy (N5, Chương 4) cho $|\lambda|^{-n} \le R/r$ với mọi $n$, điều này sai.
:::

Với một chu trình chu kỳ $p$, cùng chứng minh đó vẫn đúng với $f^p$ thay cho $f$. Các giá trị tới hạn của nó là $c, f(c), \ldots, f^{p-1}(c)$. Nếu không giá trị nào trong số đó nằm trong miền hút trực tiếp của một điểm của chu trình, định lý đơn đạo (N5, Chương 12) cho một nhánh ngược của $f^p$ trên miền hút đó. Vậy quỹ đạo của $0$ dần tới mọi chu trình hút, và có nhiều nhất một chu trình như vậy.

## Phương pháp Newton và ánh xạ hữu tỉ

Phép lặp trong mặt phẳng phức bắt đầu với phương pháp Newton $N(z) = z - p(z)/p'(z)$ cho một đa thức $p$, đây là một ánh xạ hữu tỉ. Với $z^2 - 1$, ánh xạ Newton là $N(z) = (z^2 + 1)/(2z)$, và ánh xạ Möbius $w = (z - 1)/(z + 1)$ cho
$$ \frac{N(z) - 1}{N(z) + 1} = \frac{(z - 1)^2}{(z + 1)^2} = w^2 . $$
Vậy $N$ liên hợp với ánh xạ bình phương, và bước Newton thứ $n$ từ $z_0$ có $w_n = w_0^{2^n}$. Gần nghiệm $1$, đại lượng $w$ xấp xỉ một nửa sai số $z - 1$, nên sai số gần như được bình phương ở mỗi bước. Đây là sự hội tụ bậc hai của phương pháp Newton, ở đây được nhìn trên toàn mặt phẳng. Miền hút của nghiệm $1$ là $|w| < 1$, tức nửa mặt phẳng $\operatorname{Re} z > 0$, và tập Julia là trục ảo, ảnh của đường tròn $J_0$. Với $z^3 - 1$, ánh xạ là
$$ N(z) = z - \frac{z^3 - 1}{3z^2} = \frac{2z^3 + 1}{3z^2} , $$
và mỗi căn bậc ba của $1$ là một điểm bất động siêu hút của $N$, và năm 1879 Cayley đã hỏi phương pháp này tìm ra nghiệm nào từ một điểm xuất phát cho trước [@cayley1879]. Với đa thức bậc hai, câu trả lời là nửa mặt phẳng ở phía của mỗi nghiệm, như trên. Với đa thức bậc ba, @fig:jul-newton cho thấy câu trả lời: ba miền hút có biên chung là tập Julia của $N$. Mọi điểm trên biên của một miền hút đều nằm trên biên của hai miền kia, vì với một ánh xạ hữu tỉ, tập Julia là biên của miền hút của mỗi chu trình hút [@milnor2006]. Trên một lưới $400 \times 400$ điểm của $[-2, 2]^2$, gói Go tìm được $56504$ điểm trong miền hút của $1$ và $51748$ điểm trong mỗi miền kia. Lý thuyết của Fatou và Julia bao quát các ánh xạ hữu tỉ trên mặt cầu Riemann [@julia1918; @fatou1919], và N41 sẽ đề cập đến nó.

::: figure fig:jul-newton {fig=n10-jul-newton panels=1 width=0.8}
Phương pháp Newton cho $z^3 = 1$: mỗi miền hút là phần bên trong của đường cong $|N^{12}(z) - w| = 0.3$ ứng với nghiệm $w$ của nó, nhạt cho $1$, vừa cho $e^{2\pi i/3}$ và đậm cho $e^{4\pi i/3}$. Các đường nối trắng gần biên chung là những điểm vẫn còn xa một nghiệm sau $12$ bước.
:::
