---
title: "Định lý"
source: content/G8-riemannian-geometry/06-hopf-rinow-theorem/03-hori-theorem.md
source_hash: "3f889d1a"
translator: agent
reviewed_by: ""
---

Trong mục này, $M$ là một đa tạp Riemann liên thông, nên khoảng cách $d$ của @def:tlie-riemannian-distance xác định. Ta tìm một đường cong ngắn nhất từ $p$ đến $q$. Trước hết, ta tìm hướng xuất phát của nó.

::: lemma lem:hori-small-sphere (Bước đầu tiên về phía q)
Cho $p \ne q$ là hai điểm của đa tạp liên thông $M$. Cho $0 < \delta < d(p, q)$ nhỏ đến mức $\exp_p$ là một vi phôi từ một hình cầu mở có bán kính lớn hơn $\delta$ lên một hình cầu chuẩn tắc. Khi đó có một điểm $p'$ với
$$ d(p, p') = \delta \qquad \text{và} \qquad d(p', q) = d(p, q) - \delta . $$ {#eq:hori-first-step}
:::

::: proof
Gọi $S = \{\exp_p v : |v| = \delta\}$. Theo @thm:rgeo-locally-shortest, $S$ là tập mọi điểm có khoảng cách $\delta$ đến $p$. Tập này compact, và $x \mapsto d(x, q)$ liên tục. Gọi $p'$ là một điểm của $S$ mà tại đó hàm này nhỏ nhất.

Cho $c$ là một đường cong từ $p$ đến $q$. Hàm $d(p, c(t))$ liên tục, và nó đi từ $0$ đến $d(p, q) > \delta$. Vậy $c$ gặp $S$ tại một điểm $x$. Phần của $c$ trước $x$ có độ dài ít nhất là $\delta$, và phần sau $x$ có độ dài ít nhất là $d(x, q) \ge d(p', q)$. Lấy infimum theo mọi $c$, ta được $d(p, q) \ge \delta + d(p', q)$. Bất đẳng thức tam giác là bất đẳng thức ngược lại.
:::

Phần (a) của @fig:hori-proof vẽ điểm $p'$. Chứng minh của định lý đi theo đường trắc địa từ $p$ qua $p'$.

::: figure fig:hori-proof {fig=g8-hori-proof width=1.0}
Chứng minh của @thm:hori-hopf-rinow. (a) Điểm $p'$ gần $q$ nhất trên mặt cầu nhỏ quanh $p$, và đường trắc địa $\gamma$ qua điểm đó. (b) Bước đi tại $x = \gamma(s)$. Nếu điểm gần nhất $x'$ của mặt cầu nhỏ quanh $x$ không nằm trên $\gamma$, thì đường đi ngắn nhất từ $p$ qua $x$ đến $x'$ sẽ có một chỗ gãy.
:::

::: theorem thm:hori-hopf-rinow (Hopf và Rinow)
Cho $M$ là một đa tạp Riemann liên thông với khoảng cách $d$.

1. Cho $p \in M$ là một điểm sao cho $\exp_p$ xác định trên cả $T_pM$. Khi đó với mỗi $q \in M$ có một đường trắc địa từ $p$ đến $q$ có độ dài $d(p, q)$.
2. Các điều sau tương đương với nhau.
   - (a) Có một điểm $p \in M$ sao cho $\exp_p$ xác định trên cả $T_pM$.
   - (b) Mỗi tập con đóng và bị chặn của $M$ là compact.
   - (c) Tập $M$ với $d$ là một không gian mêtric đầy đủ.
   - (d) Đa tạp $M$ là đầy đủ trắc địa.
:::

Đây là **định lý Hopf-Rinow**. Nếu (a) đến (d) đúng, thì phần 1 đúng với mỗi điểm $p$. Vậy trên một đa tạp liên thông đầy đủ, hai điểm bất kỳ luôn được nối bởi một đường trắc địa ngắn nhất.

::: proof
*Ý tưởng cho phần 1: xuất phát theo hướng của $p'$, và chứng minh rằng tại mỗi thời điểm $t$, khoảng cách đến $q$ đã giảm đi $t$.*

Cho $q \ne p$ và $r = d(p, q)$. Lấy $\delta < r$ và $p'$ từ @lem:hori-small-sphere. Khi đó $p' = \exp_p(\delta v)$ với $|v| = 1$. Theo giả thiết, đường trắc địa $\gamma(t) = \exp_p(tv)$ xác định với mọi $t \ge 0$. Đặt
$$ A = \{ t \in [\delta, r] : d(\gamma(t), q) = r - t \} . $$ {#eq:hori-good-times}
Ta chứng minh rằng $r \in A$. Khi đó $d(\gamma(r), q) = 0$, và $\gamma$ trên $[0, r]$ là một đường trắc địa có độ dài $r$ từ $p$ đến $q$.

Tập $A$ chứa $\delta$ theo @eq:hori-first-step, nên nó khác rỗng. Nó đóng, vì cả hai vế của phương trình đều liên tục theo $t$. Gọi $s$ là phần tử lớn nhất của nó, và giả sử $s < r$. Đặt $x = \gamma(s)$. Khi đó $d(x, q) = r - s > 0$.

*Bước đi tại $x$.* Ta áp dụng @lem:hori-small-sphere cho $x$ và $q$. Bổ đề cho một $\delta' > 0$ với $\delta' < r - s$ và một điểm $x'$ với $d(x, x') = \delta'$ và $d(x', q) = r - s - \delta'$. Bất đẳng thức tam giác cho
$$ d(p, x') \ge d(p, q) - d(x', q) = s + \delta' . $$ {#eq:hori-no-corner}
Gọi $c$ là đường cong đi theo $\gamma$ từ $p$ đến $x$, rồi theo đường trắc địa xuyên tâm có tốc độ đơn vị từ $x$ đến $x'$. Nó trơn từng khúc, có tốc độ đơn vị, và độ dài của nó là $s + \delta'$. Theo @eq:hori-no-corner, nó là một đường cong ngắn nhất từ $p$ đến $x'$. Vậy nó là một đường trắc địa theo @cor:rgeo-shortest-is-geodesic, và nó không có chỗ gãy tại $x$. Nó xuất phát giống như $\gamma$, nên $c = \gamma$ trên $[0, s + \delta']$, và $x' = \gamma(s + \delta')$. Do đó $d(\gamma(s + \delta'), q) = r - (s + \delta')$, và $s + \delta' \in A$. Điều này mâu thuẫn với cách chọn $s$. Vậy $s = r$, và phần 1 được chứng minh.

*(a) suy ra (b).* Cho $K$ đóng và bị chặn, với $d(p, x) \le R$ với mọi $x \in K$. Theo phần 1, mỗi $x \in K$ là $\exp_p v$ với $|v| = d(p, x) \le R$. Vậy $K$ là một tập con đóng của $\exp_p(\{|v| \le R\})$. Tập này compact, vì nó là ảnh liên tục của một tập compact. Do đó $K$ compact.

*(b) suy ra (c).* Một dãy Cauchy bị chặn. Bao đóng của nó đóng và bị chặn, nên compact theo (b). Vậy dãy này có một dãy con hội tụ, và một dãy Cauchy có một dãy con như vậy thì hội tụ.

*(c) suy ra (d).* Cho $\gamma$ là một đường trắc địa có tốc độ đơn vị trên khoảng lớn nhất của nó, và gọi $b$ là đầu mút phải. Giả sử $b < \infty$, và cho $t_k \to b$ với $t_k < b$. Khi đó $d(\gamma(t_k), \gamma(t_l)) \le |t_k - t_l|$, nên $(\gamma(t_k))$ là một dãy Cauchy. Theo (c), nó có một giới hạn $x$. Lấy $W \ni x$ và $\varepsilon$ từ @lem:rgeo-uniformly-normal. Với $k$ lớn, ta có $y = \gamma(t_k) \in W$ và $b - t_k < \varepsilon$. Vì $\exp_y$ xác định trên hình cầu bán kính $\varepsilon$ trong $T_yM$, đường trắc địa $\gamma$ chạy ít nhất đến thời điểm $t_k + \varepsilon > b$. Điều này mâu thuẫn với cách chọn $b$. Với đầu mút trái, dùng $\gamma(-t)$. Một đường trắc địa có tốc độ khác chỉ khác ở phép đổi tham số, và các đường trắc địa hằng xác định với mọi thời gian.

*(d) suy ra (a).* Điều này rõ ràng, vì $M$ khác rỗng.
:::

Chứng minh của phần 1 chỉ dùng các đường trắc địa từ $p$, và không dùng tính đầy đủ của $d$. Với các mặt, định lý này là @thm:ccs-hopf-rinow, mà G3 đã phát biểu nhưng không chứng minh.

## Các hình cầu

Với $r > 0$, hình cầu mở là $B_r(p) = \{x : d(p, x) < r\}$, và hình cầu đóng là $\bar{B}_r(p) = \{x : d(p, x) \le r\}$. Trong một không gian mêtric tổng quát, $\bar{B}_r(p)$ có thể lớn hơn bao đóng của $B_r(p)$. Trên đa tạp liên thông $M$, chúng bằng nhau. Cho $d(p, x) = r$ và $0 < \varepsilon < r$. Một đường cong từ $p$ đến $x$ có độ dài nhỏ hơn $r + \varepsilon$ có một điểm $y$ với $d(p, y) = r - \varepsilon$. Phần còn lại của đường cong ngắn hơn $2\varepsilon$, nên $d(x, y) < 2\varepsilon$ và $y \in B_r(p)$.

Điều kiện (b) đúng khi và chỉ khi mọi hình cầu đóng đều compact. Nếu $M$ không đầy đủ, các hình cầu đóng nhỏ vẫn compact, nhưng một số hình cầu đóng lớn thì không (@fig:hori-balls).

::: figure fig:hori-balls {fig=g8-hori-balls width=1.0}
Các hình cầu đóng quanh $p$ có bán kính $0.5$, $1$ và $1.5$. (a) Trong mặt phẳng, mỗi hình cầu đóng đều compact. (b) Trong mặt phẳng bỏ đi một điểm $o$ ở khoảng cách $1$ đến $p$, hình cầu bán kính $0.5$ compact. Hai hình cầu lớn hơn thì không, vì thiếu điểm $o$. Không đường cong ngắn nhất nào từ $p$ đến được các điểm trên đường nét đứt.
:::

::: pitfall pit:hori-converse (Điều mà định lý không nói)
Một đường trắc địa ngắn nhất không nhất thiết là duy nhất: hai điểm đối tâm của $S^2$ có vô số đường như vậy. Một đường trắc địa xác định với mọi thời gian không nhất thiết là ngắn nhất trên một đoạn dài. Mệnh đề đảo của phần 1 sai với đĩa mở.
:::

::: check chk:hori-theorem
1. Chứng minh của phần 1 dùng ở đâu việc $\gamma$ chạy đến thời điểm $r$?
2. Trong mặt phẳng bỏ đi gốc tọa độ, lấy $p = (-1, 0)$ và $q = (1, 0)$. Những thời điểm $t \ge 0$ nào thỏa mãn $d(\gamma(t), q) = 2 - t$ với $\gamma(t) = (-1 + t, 0)$?
3. Một đa tạp đầy đủ có hai thành phần có phải là một phản ví dụ cho phần 1 không?
:::
