---
title: Các hệ quả của tiêu chuẩn
source: content/N3-real-analysis/13-lebesgue/04-leb-consequences.md
source_hash: "5e4671b2"
translator: agent
reviewed_by: ""
---

Tiêu chuẩn Lebesgue biến các câu hỏi về tổng trên và tổng dưới thành các câu hỏi về tập các điểm gián đoạn. Khi đó nhiều sự kiện của N1 suy ra được trong vài dòng. Tiêu chuẩn này cũng cho một tập đóng không nhỏ, và cùng với nó một hàm bị chặn là giới hạn của các hàm khả tích nhưng không khả tích.

## Đại số các hàm khả tích

::: proposition prop:leb-compositions (Các phép toán giữ tính khả tích)
Cho $f$ và $g$ khả tích trên $[a, b]$.

1. Các hàm $f + g$, $f g$ và $|f|$ khả tích.
2. Nếu $\varphi$ liên tục trên một khoảng đóng bị chặn chứa $f([a, b])$, thì $\varphi \circ f$ khả tích.
3. Nếu $|g(x)| \ge c$ với mọi $x$ và một $c > 0$ nào đó, thì $1/g$ khả tích.
:::

::: proof
Cho $D_f$ và $D_g$ là tập các điểm gián đoạn của $f$ và $g$. Chúng có độ đo không theo @thm:leb-criterion, và $D_f \cup D_g$ cũng vậy theo @prop:leb-countable-union. Mỗi hàm trong danh sách đều bị chặn, và nó liên tục tại mỗi điểm nằm ngoài $D_f \cup D_g$. Chẳng hạn, $\varphi \circ f$ bị chặn vì $\varphi$ liên tục trên một khoảng compact, và nó liên tục tại mọi chỗ $f$ liên tục. Vậy tập các điểm gián đoạn của mỗi hàm là một tập con của một tập có độ đo không. Một tập con của một tập có độ đo không có độ đo không, và @thm:leb-criterion cho kết quả.
:::

N1 đã chứng minh các trường hợp $f + g$ và $|f|$ bằng các tổng, và trường hợp $f g$ bằng một ước lượng riêng (@exr:ri-product). Với tiêu chuẩn này, mọi trường hợp có cùng một chứng minh. Hợp $f \circ g$ của hai hàm khả tích không nhất thiết khả tích, ngay cả khi $f$ chỉ có một điểm gián đoạn (@exr:leb-composition-fails). Không thể làm yếu tính liên tục của $\varphi$ trong phần 2 thành tính khả tích.

## Hàm đơn điệu và hàm Thomae

Một hàm đơn điệu có nhiều nhất đếm được điểm gián đoạn (@prop:monotone-discontinuities-countable). Một tập đếm được có độ đo không. Vậy @thm:leb-criterion cho lại @thm:monotone-integrable.

Hàm Thomae $T$ có $T(p/q) = 1/q$ với một phân số tối giản $p/q$ có $q \ge 1$, và $T(x) = 0$ với $x$ vô tỉ. Nó liên tục tại mỗi điểm vô tỉ và gián đoạn tại mỗi điểm hữu tỉ (@prop:cont-thomae). Tập các số hữu tỉ có độ đo không, nên $T$ khả tích trên $[0, 1]$. Mỗi mảnh của một phân hoạch chứa một điểm vô tỉ, nên $L(T, P) = 0$ với mọi $P$, và tích phân bằng $0$.

@fig:leb-thomae minh họa tổng trên với mười mảnh bằng nhau. Các tổng trên $U(T, P_n)$ với $n$ mảnh bằng nhau là $0.4567$, $0.1308$, $0.0374$ và $0.0111$ với $n = 10$, $100$, $1000$ và $10\,000$. Chúng dần tới $0$, nhưng chậm. Khi $n$ tăng lên $10$ lần, tổng trên giảm đi khoảng $3.4$ lần, gần với $\sqrt{10} \approx 3.16$.

::: figure fig:leb-thomae {fig=n3-leb-thomae width=0.85}
Hàm Thomae trên $[0, 1]$, được vẽ tại các phân số có mẫu số nhiều nhất $20$, và tổng trên với mười mảnh bằng nhau. Trên mỗi mảnh, cận trên đúng bằng $1/q$ với $q$ là mẫu số nhỏ nhất của một phân số trong mảnh. Tổng trên bằng $0.4567$, và tổng dưới bằng $0$.
:::

## Một tập Cantor béo

Tập Cantor có độ đo không (@ex:leb-cantor-null), vì các khoảng bị bỏ đi có tổng độ dài $1$. Nếu ta bỏ đi ít hơn, tập còn lại vẫn đóng và không chứa khoảng nào, nhưng nó không nhỏ.

Đặt $S_0 = [0, 1]$. Nếu $S_{k-1}$ là hợp của $2^{k-1}$ khoảng đóng rời nhau có độ dài bằng nhau, bỏ đi khỏi mỗi khoảng đó khoảng mở ở giữa có độ dài $4^{-k}$. Kết quả $S_k$ là hợp của $2^k$ khoảng đóng rời nhau có độ dài bằng nhau. Tổng độ dài bị bỏ đi ở bước $k$ là $2^{k-1} 4^{-k} = 2^{-k-1}$, nên
$$ |S_k| = 1 - \sum_{j=1}^{k} 2^{-j-1} = \frac12 + 2^{-k-1} , $$ {#eq:leb-fat-length}
trong đó $|S_k|$ là tổng độ dài các khoảng của $S_k$. Khi đó mỗi khoảng của $S_k$ có độ dài $(\frac12 + 2^{-k-1}) 2^{-k}$, lớn hơn $4^{-k-1}$, nên bước tiếp theo làm được. Tập $S = \bigcap_k S_k$ là một **tập Cantor béo**.

::: proposition prop:leb-fat-cantor (Tập Cantor béo)
Tập Cantor béo $S$ đóng, không chứa khoảng nào có độ dài dương, và không có độ đo không. Hàm chỉ tiêu $\mathbf 1_S$ của nó gián đoạn tại mỗi điểm của $S$ và liên tục tại mỗi điểm của $[0, 1] \setminus S$. Vậy $\mathbf 1_S$ không khả tích Riemann.
:::

::: proof
Mỗi $S_k$ đóng, nên $S$ đóng. Mỗi khoảng của $S_k$ có độ dài nhiều nhất $2^{-k}$, và một khoảng nằm trong $S$ thì nằm trong một khoảng của $S_k$ với mọi $k$. Vậy nó có độ dài $0$.

Giả sử các khoảng mở $I_1, I_2, \dots$ phủ $S$ với tổng độ dài nhỏ hơn $\frac12$. Các khoảng mở bị bỏ đi có tổng độ dài $\frac12$, và cùng với các $I_j$, chúng tạo thành một họ đếm được các khoảng mở phủ $[0, 1]$. Tổng độ dài của họ này nhỏ hơn $1$, mâu thuẫn với @thm:leb-interval-not-null. Vậy $S$ không có độ đo không.

Cho $x \in S$. Mỗi khoảng quanh $x$ không nằm trong $S$, nên nó chứa những điểm mà $\mathbf 1_S = 0$, và $\omega_{\mathbf 1_S}(x) = 1$. Phần bù của $S$ trong $[0, 1]$ mở trong $[0, 1]$, và $\mathbf 1_S = 0$ trên đó, nên $\mathbf 1_S$ liên tục ở đó. Tập các điểm gián đoạn là $S$, và @thm:leb-criterion chỉ ra rằng $\mathbf 1_S$ không khả tích.
:::

@fig:leb-fat-cantor minh họa các bước đầu và các ô xấu của $\mathbf 1_S$. Các hàm $\mathbf 1_{S_k}$ là hàm bậc thang, nên chúng khả tích, với các tích phân $\frac12 + 2^{-k-1}$. Chúng giảm tới $\mathbf 1_S$ tại mỗi điểm. Giới hạn không khả tích, nên giới hạn từng điểm của một dãy giảm các hàm khả tích, tất cả đều bị chặn bởi $1$, có thể không khả tích. Theo ngôn ngữ của @alg:leb-bad-intervals, chương trình `oscillation` cho $\beta_n = 0.5605$ với $n = 1024$ và $\beta_n = 0.5078$ với $n = 65\,536$, với $\varepsilon = \frac12$. Độ dài xấu dần tới $|S| = \frac12$ chứ không dần tới $0$.

::: figure fig:leb-fat-cantor {fig=n3-leb-fat-cantor width=0.85}
(a) Các bước $S_0, \dots, S_4$ của tập Cantor béo. Ở bước $k$, khoảng ở giữa có độ dài $4^{-k}$ bị bỏ đi khỏi mỗi khoảng trong $2^{k-1}$ khoảng, và tổng độ dài dần tới $\frac12$. (b) Tổng độ dài $\beta_n$ của các ô xấu của $\mathbf 1_S$ với $n = 2^4, \dots, 2^{16}$ ô, với $\varepsilon = \frac12$. Nó dần tới $\frac12$, nên $\mathbf 1_S$ không khả tích.
:::

Tích phân trên của $\mathbf 1_S$ bằng $\frac12$, vì $\mathbf 1_{S_k} \ge \mathbf 1_S$ và vì $U(\mathbf 1_S, P) \ge \frac12$ với mọi phân hoạch $P$. Với bất đẳng thức thứ hai, các mảnh của $P$ gặp $S$ phủ $S$, và lập luận trong chứng minh ở trên áp dụng được cho chúng. Tích phân dưới bằng $0$, vì mỗi mảnh của một phân hoạch gặp một khoảng bị bỏ đi. Một lý thuyết tích phân muốn gán cho $\mathbf 1_S$ tích phân $\frac12$, giới hạn của các tích phân của $\mathbf 1_{S_k}$, cần nhiều hơn các tổng Riemann.

::: remark rem:leb-volterra (Hàm Volterra)
Một tập Cantor béo cũng cho một đạo hàm không khả tích. Volterra đã dựng một hàm $V$ trên $[0, 1]$ khả vi tại mọi điểm, với đạo hàm $V'$ bị chặn, sao cho $V'$ gián đoạn tại mỗi điểm của một tập Cantor béo. Theo @thm:leb-criterion, $V'$ không khả tích Riemann. Vậy định lý cơ bản của giải tích dưới dạng $\int_a^b V' = V(b) - V(a)$ thậm chí không phát biểu được cho $V$ với tích phân Riemann. @exr:leb-volterra phác thảo cách dựng.
:::

::: check chk:leb-consequences
1. Hàm $\sqrt{T}$, với $T$ là hàm Thomae, có khả tích trên $[0, 1]$ không? Tích phân của nó bằng bao nhiêu?
2. Vì sao một tập con của một tập có độ đo không là một tập có độ đo không?
3. Hàm chỉ tiêu của phần bù của tập Cantor béo có khả tích trên $[0, 1]$ không?
:::
