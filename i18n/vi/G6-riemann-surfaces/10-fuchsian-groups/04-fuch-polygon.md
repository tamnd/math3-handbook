---
title: "Định lý đa giác Poincaré"
source: content/G6-riemann-surfaces/10-fuchsian-groups/04-fuch-polygon.md
source_hash: "267e2689"
translator: agent
reviewed_by: ""
---

Mục 10.3 đi từ một nhóm tới một đa giác. Bây giờ ta bắt đầu với một đa giác và một phép ghép cạnh, và hỏi đa giác đó có phải là một viên lát hay không. Điều duy nhất cần kiểm tra là tổng các góc tại các đỉnh được dán với nhau.

## Chu trình đỉnh

Cho $P$ là một đa giác trắc địa compact với một phép ghép cạnh $s \mapsto g_s$. Ta đi quanh $P$ ngược chiều kim đồng hồ. Cho $s$ là cạnh bắt đầu tại đỉnh $v$. Vì $P$ và $g_s P$ nằm ở hai phía khác nhau của $s'$, ánh xạ $g_s$ đảo chiều, và $\sigma(v) = g_s(v)$ là đỉnh nơi $s'$ kết thúc. Vậy $\sigma$ là một hoán vị của các đỉnh, và các chu trình của nó là các *chu trình đỉnh* của $P$. Chúng là các tập đỉnh được dán thành một điểm.

Cho $v_0$ là một đỉnh, $v_k = \sigma^k(v_0)$, cho $s_k$ là cạnh bắt đầu tại $v_k$, và cho $n$ là độ dài của chu trình, nên $v_n = v_0$. Đặt
$$ h_0 = 1 , \qquad h_k = g_{s_0}^{-1} g_{s_1}^{-1} \cdots g_{s_{k-1}}^{-1} . $$ {#eq:fuch-cycle}
Khi đó $h_k v_k = v_0$. Các đa giác $h_k P$ và $h_{k+1} P$ có chung cạnh $h_k s_k$ và nằm ở hai phía khác nhau của cạnh đó. Vậy $P, h_1 P, h_2 P, \dots$ nằm quanh $v_0$ theo thứ tự cùng chiều kim đồng hồ, mỗi đa giác kề với đa giác trước nó (@fig:fuch-triangle). Từ cạnh $s_0$ tới cạnh $h_n s_n = h_n s_0$, ta quay một góc bằng tổng các góc của $P$ tại $v_1, \dots, v_n$, gọi là *tổng các góc* của chu trình. Vậy $h_n$ là phép quay quanh $v_0$ một góc bằng tổng các góc, theo chiều kim đồng hồ.

## Định lý

::: theorem thm:fuch-poincare-polygon (Định lý đa giác Poincaré, trường hợp compact) {lean="none: chứng minh cần một lập luận phủ cho phép lát bởi các ảnh của đa giác, mà Mathlib không có"}
Cho $P$ là một đa giác trắc địa compact với một phép ghép cạnh $s \mapsto g_s$. Giả sử với mỗi chu trình đỉnh, tổng các góc bằng $\frac{2 \pi}{m}$ với một số nguyên $m \geq 1$. Cho $\Gamma$ là nhóm sinh bởi các $g_s$.

1. Nhóm $\Gamma$ là một nhóm Fuchs, $P$ là một miền cơ bản của nó, và $H/\Gamma$ là không gian thu được từ $P$ bằng cách dán $s$ với $s'$ qua $g_s$ với mỗi $s$.
2. Nhóm con ổn định $\Gamma_v$ của một đỉnh $v$ có $m$ phần tử, trong đó $\frac{2 \pi}{m}$ là tổng các góc của chu trình của nó. Mỗi điểm của $P$ không phải là đỉnh có nhóm con ổn định tầm thường.
3. Mọi quan hệ giữa các $g_s$ đều suy ra từ $g_{s'} = g_s^{-1}$ và các quan hệ $h_n^m = 1$, mỗi chu trình một quan hệ.
:::

::: proof
Cho $G$ là nhóm có một phần tử sinh cho mỗi cạnh và các quan hệ của phần 3. Các quan hệ này đúng trong $\Gamma$, vì $h_n$ là một phép quay một góc $\frac{2 \pi}{m}$. Vậy có một đồng cấu từ $G$ lên $\Gamma$, và $G$ tác động trên $H$ qua đồng cấu đó. Ta dán các bản sao $\{ g \} \times P$ của $P$, mỗi bản sao ứng với một $g \in G$. Cho $Z$ là thương của $G \times P$, với $G$ rời rạc, theo quan hệ tương đương sinh bởi
$$ (g, x) \sim (g g_s^{-1}, g_s x) \qquad (x \in s) . $$ {#eq:fuch-gluing}
Ánh xạ $\varphi(g, x) = gx$ được xác định tốt trên $Z$. Ta chứng tỏ rằng $\varphi \colon Z \to H$ là một phép đồng phôi.

*Các đĩa.* Ta khẳng định rằng mỗi điểm $z = [(g, x)]$ của $Z$ có một lân cận $N_\varepsilon(z)$ mà $\varphi$ ánh xạ đồng phôi lên đĩa $B(gx, \varepsilon)$ bán kính $\varepsilon$ quanh $gx$, nếu $\varepsilon$ đủ nhỏ. Nhờ tác động của $G$, ta có thể lấy $g = 1$. Nếu $x$ là một điểm trong của $P$ thì lớp của nó có một phần tử. Nếu $x$ nằm bên trong một cạnh thì lớp gồm $(1, x)$ và $(g_s^{-1}, g_s x)$, và ta dán hai nửa đĩa. Cho $x = v_0$ là một đỉnh. Lớp gồm các phần tử $(h_k, v_k)$, $k \geq 0$, trong đó bây giờ $h_k$ là tích @eq:fuch-cycle trong $G$. Ta có $v_{nm} = v_0$ và $h_{nm} = h_n^m = 1$. Với $0 < k < nm$, ta có $(h_k, v_k) \neq (1, v_0)$. Điều này rõ ràng nếu $v_k \neq v_0$, còn trong trường hợp ngược lại thì $k = nj$, và $h_n^j$ tác động như một phép quay một góc $\frac{2 \pi j}{m}$. Vậy lớp có $nm$ phần tử. Các hình quạt $h_k (P \cap B(v_k, \varepsilon))$, $nm$ cái, nằm quanh $v_0$, mỗi hình quạt được dán với hình tiếp theo dọc một bán kính, với tổng các góc $m \cdot \frac{2 \pi}{m} = 2 \pi$. Vậy chúng tạo thành đĩa $B(v_0, \varepsilon)$ đúng một lần.

*Tính Hausdorff.* Cho $z \neq z'$ trong $Z$. Nếu $\varphi(z) \neq \varphi(z')$ thì nghịch ảnh của các đĩa rời nhau tách chúng. Nếu $\varphi(z) = \varphi(z') = w$, lấy $\varepsilon$ đủ nhỏ cho cả hai điểm. Một điểm chung của $N_\varepsilon(z)$ và $N_\varepsilon(z')$ nằm trong một bản sao $\{ g \} \times P$ thuộc về cả hai lân cận. Khi đó cả hai lớp đều chứa $(g, g^{-1} w)$, và $z = z'$.

*Một bán kính chung.* Ta tìm $r > 0$ sao cho $\varepsilon = r$ dùng được với mọi $z$. Với $x \in P$, cho $\varepsilon_x$ dùng được với $[(1, x)]$. Nếu $y \in P$ và $d(x, y) < \frac{1}{2} \varepsilon_x$ thì nghịch ảnh của $B(y, \frac{1}{2} \varepsilon_x)$ trong $N_{\varepsilon_x}$ cho thấy $\frac{1}{2} \varepsilon_x$ dùng được với $[(1, y)]$. Hữu hạn đĩa $B(x, \frac{1}{2} \varepsilon_x)$ phủ tập compact $P$. Cho $r$ là bán kính nhỏ nhất trong số các bán kính của chúng.

*Phủ.* Cho $w \in H$ và $U = B(w, \frac{r}{2})$. Nếu $\varphi(z) \in U$ thì $U \subset B(\varphi(z), r)$, và $N_r(z)$ chứa một tập mở $V_z$ với $z \in V_z$ mà $\varphi$ ánh xạ đồng phôi lên $U$. Nếu $V_z$ gặp $V_{z'}$ thì chúng bằng nhau, vì hai ánh xạ ngược $U \to Z$ trùng nhau trên một tập mở, đóng và khác rỗng. Để có tính đóng, ta dùng việc $Z$ Hausdorff. Vậy $\varphi^{-1}(U)$ là hợp rời của các lá như vậy. Nếu nó rỗng với một $w$ thì không điểm nào của $U$ nằm trong ảnh. Vậy ảnh vừa mở vừa đóng, và $\varphi$ là toàn ánh. Do đó $\varphi$ là một ánh xạ phủ.

Không gian $Z$ liên thông, vì $P$ liên thông và các bản sao ứng với $g$ và $g g_s^{-1}$ có chung một cạnh. Vì $H$ đơn liên, ánh xạ đồng nhất của $H$ có một phép nâng $H \to Z$ đi qua một điểm $z$ bất kỳ (@cor:covr-simply-connected-lift). Ảnh của nó vừa mở vừa đóng, nên bằng $Z$, và $\varphi$ là một phép đồng phôi.

*Các khẳng định.* Nếu $g \in G$ tác động như ánh xạ đồng nhất thì $\varphi(g, x) = \varphi(1, x)$ với một điểm trong $x$ của $P$, nên $(g, x) \sim (1, x)$ và $g = 1$. Vậy $G = \Gamma$, và đó là phần 3. Các tập $gP$ phủ $H$. Nếu $x$ là một điểm trong của $P$ và $x = gy$ với $y \in P$ thì $(1, x) \sim (g, y)$, nên $g = 1$. Vậy $P$ là một miền cơ bản. Đặc biệt, $gx$ nằm ngoài một lân cận cố định của $x$ với mọi $g \neq 1$, nên $\Gamma$ rời rạc. Nhóm con ổn định của $x \in P$ gồm các $g$ với $(g, x) \sim (1, x)$. Các lớp ở trên cho phần 2. Hai điểm $x$, $y$ của $P$ nằm trên cùng một quỹ đạo đúng khi $(1, x) \sim (g, y)$ với một $g$ nào đó, tức là khi chúng được dán với nhau. Vậy $P \to H/\Gamma$ cảm sinh một song ánh liên tục từ không gian dán lên $H/\Gamma$. Không gian dán là compact. Không gian $H/\Gamma$ là Hausdorff với mọi nhóm Fuchs $\Gamma$. Thật vậy, cho $x$ và $y$ là các điểm thuộc hai quỹ đạo khác nhau, và $K$ là một đĩa đóng chứa cả hai điểm trong phần trong của nó. Theo @thm:fuch-discrete, chỉ có hữu hạn $gK$ gặp $K$, và $gx \neq y$ với mọi $g$. Vậy các đĩa nhỏ quanh $x$ và $y$ có các quỹ đạo rời nhau. Do đó song ánh là một phép đồng phôi.
:::

Đây là trường hợp compact của **định lý đa giác Poincaré** [@poincare1882]. Định lý cũng đúng cho một đa giác có các đỉnh ở vô cực, nếu với mỗi chu trình gồm các đỉnh như vậy, phần tử $h_n$ của @eq:fuch-cycle là parabolic. Ta phát biểu điều này mà không chứng minh [@beardon1983] và chỉ dùng nó trong các nhận xét.

::: figure fig:fuch-triangle {fig=g6-fuch-triangle width=1.0}
(a) Một chu trình đỉnh có độ dài $n = 2$ với tổng các góc $\frac{2 \pi}{3}$. Ba lần hai bản sao của $P$ lấp đầy đĩa quanh $v_0$. (b) Phép lát đĩa bằng các tam giác với các góc $\frac{\pi}{2}$, $\frac{\pi}{3}$, $\frac{\pi}{7}$. Một tam giác được tô đậm cùng với một tam giác trắng kề nó tạo thành một miền cơ bản của nhóm $\Delta(2, 3, 7)$. Mười bốn tam giác quanh một điểm có các góc $\frac{\pi}{7}$ tạo thành một thất giác của phép lát $\{ 7, 3 \}$.
:::

::: example ex:fuch-octagon-group (Nhóm bát giác)
Cho $P$ là bát giác của @ex:fuch-octagon. Theo @prop:svk-surfaces, từ dán của nó biến mọi đỉnh thành một điểm, nên có một chu trình, với tổng các góc $8 \cdot \frac{\pi}{4} = 2 \pi$ và $m = 1$. Vậy các ảnh của $P$ lát kín đĩa. Nhóm $\Gamma$ không có phần tử eliptic, và $\mathbb{D}/\Gamma$ là một mặt compact có giống $2$. Theo phần 3, quan hệ duy nhất là $h_8 = 1$, và nó có dạng của quan hệ của $\pi_1(M_2)$ trong @prop:svk-surfaces.
:::

Tương tự, đa giác đều có $4g$ cạnh và các góc $\frac{2 \pi}{4g}$ cho một mặt với mỗi giống $g \geq 2$.

## Nhóm tam giác

::: proposition prop:fuch-triangle-groups (Nhóm tam giác) {lean="none: chứng minh dùng định lý đa giác Poincaré và diện tích hyperbolic, mà Mathlib không có"}
Cho $p, q, r \geq 2$ là các số nguyên với $\frac{1}{p} + \frac{1}{q} + \frac{1}{r} < 1$. Có một tam giác trắc địa $ABC$ với các góc $\frac{\pi}{p}$, $\frac{\pi}{q}$, $\frac{\pi}{r}$ tại $A$, $B$, $C$. Cho $x$ và $y$ là các phép quay quanh $A$ và $B$ các góc $\frac{2 \pi}{p}$ và $\frac{2 \pi}{q}$, cả hai đều ngược chiều kim đồng hồ. Nhóm $\Delta(p, q, r)$ sinh bởi $x$ và $y$ là một nhóm Fuchs, với các quan hệ $x^p = y^q = (xy)^r = 1$, và mọi quan hệ khác đều suy ra từ chúng. Tam giác cùng với ảnh đối xứng của nó qua $AB$ tạo thành một miền cơ bản có diện tích $2 \pi \big( 1 - \frac{1}{p} - \frac{1}{q} - \frac{1}{r} \big)$.
:::

::: proof
Đặt $A = 0$ trong $\mathbb{D}$, một cạnh trên bán kính $[0, 1)$ và một cạnh khác trên tia có góc $\frac{\pi}{p}$. Cho $B$ nằm trên $[0, 1)$, và vẽ đường trắc địa qua $B$ tạo với $BA$ góc $\frac{\pi}{q}$. Nếu $B$ gần $0$ thì tam giác nhỏ và diện tích của nó dần tới $0$, nên góc tại $C$ dần tới $\pi - \frac{\pi}{p} - \frac{\pi}{q} > \frac{\pi}{r}$. Nếu $B$ gần đường tròn đơn vị thì đường trắc địa qua $B$ nằm gần điểm $1$ và không gặp tia. Vậy khi $B$ di chuyển ra xa $0$, điểm $C$ chạm tới đường tròn đơn vị. Cho tới lúc đó, góc tại $C$ thay đổi liên tục, và nó dần tới $0$. Vậy nó nhận giá trị $\frac{\pi}{r}$.

Đặt tên $A$, $B$, $C$ theo chiều ngược chiều kim đồng hồ. Cho $C'$ là ảnh đối xứng của $C$, và cho $P$ là tứ giác $A C' B C$. Các góc của nó tại $A$, $C'$, $B$, $C$ là $\frac{2 \pi}{p}$, $\frac{\pi}{r}$, $\frac{2 \pi}{q}$, $\frac{\pi}{r}$. Chúng không vượt quá $\pi$, nên $P$ lồi. Ánh xạ $x$ đưa cạnh $AC'$ tới $AC$, và $y$ đưa $BC$ tới $BC'$. Đây là một phép ghép cạnh với các chu trình $\{ A \}$, $\{ B \}$ và $\{ C, C' \}$, có tổng các góc là $\frac{2 \pi}{p}$, $\frac{2 \pi}{q}$ và $\frac{2 \pi}{r}$. Sai khác nghịch đảo, các quan hệ của các chu trình là $x^p = 1$, $y^q = 1$ và $(xy)^r = 1$, vì $y$ đưa $C$ tới $C'$ và $x$ đưa $C'$ trở lại $C$. Bây giờ áp dụng @thm:fuch-poincare-polygon và @prop:fuch-triangle-area.
:::

Các nhóm $\Delta(p, q, r)$ là các **nhóm tam giác**. @fig:fuch-triangle (b) vẽ $(2, 3, 7)$.

::: check chk:fuch-polygon
1. Một hình vuông với các cạnh đối được dán với nhau có một chu trình đỉnh. Vì sao không có hình vuông nào trong $H$ thỏa mãn điều kiện của định lý với cách dán này và $m = 1$? Những góc nào cho $m = 2$?
2. Với những $n \geq 3$ nào thì tồn tại thất giác đều với các góc $\frac{2 \pi}{n}$?
3. Tìm diện tích của miền cơ bản của $\Delta(2, 4, 5)$.
:::
