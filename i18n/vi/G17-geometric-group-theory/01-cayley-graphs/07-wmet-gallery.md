---
title: "Bốn nhóm cần nhớ"
source: content/G17-geometric-group-theory/01-cayley-graphs/07-wmet-gallery.md
source_hash: "b5e16b9c"
translator: agent
reviewed_by: ""
---

Bốn nhóm trở lại nhiều lần trong cuốn sách này: nhóm $\mathbb{Z}^n$, nhóm Heisenberg nguyên, nhóm người thắp đèn và $BS(1, 2)$. Với mỗi nhóm, ta muốn có một dạng chuẩn tắc, tức là một tên gọi duy nhất cho mỗi phần tử, và một ước lượng của độ dài từ. Trong $\mathbb{Z}^n$ với cơ sở chính tắc, phần tử $v$ có độ dài $|v_1| + \dots + |v_n|$. Mỗi nhóm trong ba nhóm còn lại cần một ý tưởng.

## Nhóm Heisenberg

::: definition def:wmet-heisenberg (Nhóm Heisenberg)
**Nhóm Heisenberg nguyên** $H(\mathbb{Z})$ là nhóm các ma trận
$$ (p, q, r) = \begin{pmatrix} 1 & p & r \\ 0 & 1 & q \\ 0 & 0 & 1 \end{pmatrix} , \quad p, q, r \in \mathbb{Z} . $$
Ta viết $x = (1, 0, 0)$, $y = (0, 1, 0)$ và $z = (0, 0, 1)$.
:::

Tích được cho bởi $(p, q, r)(p', q', r') = (p + p', q + q', r + r' + pq')$. Vậy $z$ giao hoán với mọi phần tử, và $[x, y] = z$, vì $xy = (1, 1, 1)$ và $yx = (1, 1, 0)$. Ta có $(p, q, r) = z^r y^q x^p$. Đây là dạng chuẩn tắc, và $x$ cùng $y$ sinh ra $H(\mathbb{Z})$. Tâm là $\langle z \rangle$, và thương theo tâm là $\mathbb{Z}^2$. Phép nhân bên phải với $x^{\pm 1}$ chỉ thay đổi $p$, một lượng $\pm 1$. Phép nhân bên phải với $y^{\pm 1}$ thay đổi $q$ một lượng $\pm 1$ và thay đổi số ở góc $r$ một lượng $\pm p$. Vậy số ở góc tăng với tốc độ $p$, giống như một diện tích (@fig:wmet-heisenberg).

::: figure fig:wmet-heisenberg {fig=g17-wmet-heisenberg width=0.95}
Hình cầu bán kính $4$ quanh $1$ trong nhóm Heisenberg với các phần tử sinh $x$ và $y$. Hình cầu có $135$ phần tử, được vẽ tại các điểm $(p, q, r)$ trong không gian, với đơn vị ngắn hơn cho $r$. Mỗi cạnh đi từ $g$ đến $gx$ hoặc $gy$. Các cạnh của $x$ nằm ngang, và các cạnh của $y$ đi lên với độ dốc $p$. Đường đi nét đậm đọc $xyx^{-1}y^{-1}$ từ $1$ và kết thúc tại $z$.
:::

::: proposition prop:wmet-heisenberg-centre (Độ dài trong tâm)
Với các phần tử sinh $x$ và $y$ của $H(\mathbb{Z})$, ta có $|z^{n^2}| \le 4n$ với $n \ge 1$, và
$$ 2 \sqrt{k} \le |z^k| \le 4 \sqrt{k} + 4 \quad \text{với } k \ge 1 . $$ {#eq:wmet-heisenberg-centre}
:::

::: proof
Cho một từ có $i$ chữ cái $x^{\pm 1}$ và $j$ chữ cái $y^{\pm 1}$. Trong khi đọc từ đó, ta luôn có $|p| \le i$, và mỗi chữ cái trong $j$ chữ cái $y^{\pm 1}$ thay đổi số ở góc một lượng $|p|$. Vậy số ở góc của tích có giá trị tuyệt đối không quá $ij \le \frac14 (i + j)^2$. Với $z^k$, điều này cho $k \le \frac14 |z^k|^2$.

Để có cận trên, đặt $n = \lceil \sqrt{k} \rceil$ và $k = nm + r$ với $0 \le r < n$. Nếu $r = 0$, lấy từ $x^n y^m x^{-n} y^{-m}$. Số ở góc chỉ thay đổi khi $p = n$, nên cuối cùng nó bằng $nm = k$. Nếu $r > 0$, lấy từ $x^n y^m x^{-(n-r)} y x^{-r} y^{-(m+1)}$. Có một chữ cái $y$ được đọc tại $p = r$, nên số ở góc cuối cùng bằng $nm + r = k$, còn $p$ và $q$ cuối cùng bằng $0$. Từ này có độ dài $2n + 2m + 2$, hoặc $2n + 2m$ nếu $r = 0$. Vì $n \le \sqrt{k} + 1$ và $m \le k/n \le \sqrt{k}$, độ dài này không quá $4\sqrt{k} + 4$. Với $k = n^2$, nó bằng $4n$.
:::

Vậy $|z^{100}| \le 40$, dù $z^{100}$ cần $100$ bước ở bên trong $\langle z \rangle$.

::: definition def:wmet-distortion (Độ méo)
Cho $H$ là một nhóm con của $G$, với các tập hữu hạn $T$ và $S$ các phần tử sinh của $H$ và $G$. **Độ méo của một nhóm con** $H$ là hàm $\Delta$ mà $\Delta(n)$ là độ dài lớn nhất $|h|_T$ của một phần tử $h \in H$ với $|h|_S \le n$. Nhóm con này *không méo* nếu $\Delta(n) \le Cn$ với một hằng số $C$ và mọi $n$, và trong trường hợp ngược lại thì nó *bị méo*.
:::

Theo @prop:wmet-change-generators, các tập phần tử sinh hữu hạn khác chỉ thay đổi $\Delta$ theo các nhân tử hằng số, ở $n$ và ở giá trị. Theo @eq:wmet-heisenberg-centre, tâm của nhóm Heisenberg có $\Delta(n) \le \frac14 n^2$ và $\Delta(4n) \ge n^2$. Vậy độ méo của nó có dạng bậc hai.

## Nhóm người thắp đèn

Một con phố có một ngọn đèn tại mỗi số nguyên, và một người đi trên phố đó. Trạng thái là một cặp $(A, p)$: tập hữu hạn $A \subseteq \mathbb{Z}$ các đèn sáng và vị trí $p \in \mathbb{Z}$ của người đó. Người này có thể bật tắt ngọn đèn ở chỗ mình đứng, hoặc đi một bước (@fig:wmet-lamplighter).

::: definition def:wmet-lamplighter (Nhóm người thắp đèn)
**Nhóm người thắp đèn** $L_2$ là tập các cặp này với tích $(A, p)(B, q) = (A \mathbin{\triangle} (B + p), p + q)$, trong đó $\triangle$ là hiệu đối xứng. Các phần tử sinh của nó là $a = (\{0\}, 0)$ và $t = (\varnothing, 1)$.
:::

Phép nhân bên phải với $a$ bật tắt ngọn đèn tại $p$, và phép nhân bên phải với $t$ đưa người đó từ $p$ đến $p + 1$. Vậy $L_2$ là một tích nửa trực tiếp của $\bigoplus_{\mathbb{Z}} \mathbb{Z}/2$ và $\mathbb{Z}$, cũng được viết là $\mathbb{Z}/2 \wr \mathbb{Z}$. Mỗi phần tử $a_i = t^i a t^{-i} = (\{i\}, 0)$ bật tắt một ngọn đèn. Chúng giao hoán với nhau và có cấp $2$. Các từ quan hệ $a^2$ và $[a_i, a_j]$ cho một phép trình bày của $L_2$. Nhờ chúng, mỗi từ có thể được sắp xếp thành một tích của các $a_i$ khác nhau và một lũy thừa của $t$.

::: proposition prop:wmet-lamplighter-length (Độ dài trong nhóm người thắp đèn)
Cho $g = (A, p)$, và gọi $l \le 0$ và $r \ge 0$ là phần tử nhỏ nhất và phần tử lớn nhất của $A \cup \{ 0, p \}$. Khi đó
$$ |g| = |A| + (r - l) + \min \left( |l| + r - p , \ r + p - l \right) . $$ {#eq:wmet-lamplighter-length}
:::

::: proof
Một từ theo $a$ và $t$ gọi tên $g$ mô tả một chuyến đi của người đó từ $0$ đến $p$. Người đó bật tắt mỗi ngọn đèn trong $A$ ít nhất một lần, nên có ít nhất $|A|$ chữ cái $a^{\pm 1}$, và chuyến đi ghé qua $l$ và $r$. Nếu ghé qua $l$ trước, nó có ít nhất $|l| + (r - l) + (r - p)$ bước. Nếu ghé qua $r$ trước, nó có ít nhất $r + (r - l) + (p - l)$ bước. Điều này chứng minh rằng $|g|$ không nhỏ hơn vế phải. Theo chiều ngược lại, lấy chuyến đi ngắn hơn trong hai chuyến $0 \to l \to r \to p$ và $0 \to r \to l \to p$. Nó đi qua mỗi điểm của $A$, và người đó bật tắt mỗi ngọn đèn trong $A$ ở lần ghé đầu tiên.
:::

::: figure fig:wmet-lamplighter {fig=g17-wmet-lamplighter width=0.95}
Phần tử $(\{ -2, 3 \}, 1)$ của nhóm người thắp đèn: các đèn tại $-2$ và $3$ sáng, và người đó dừng lại tại $1$. Chuyến đi sang trái trước có $9$ bước, và chuyến đi sang phải trước có $11$ bước. Vậy độ dài là $2 + 5 + \min(4, 6) = 11$ theo @eq:wmet-lamplighter-length.
:::

## Một nhóm biết nhân đôi

::: definition def:wmet-bs (Các nhóm Baumslag-Solitar)
Với các số nguyên $m, n \ne 0$, **nhóm Baumslag-Solitar** $BS(m, n)$ là $\langle a, t \mid t a^m t^{-1} = a^n \rangle$.
:::

Ở đây ta lấy $BS(1, 2)$, với hệ thức $tat^{-1} = a^2$. Phép liên hợp bởi $t$ nhân đôi số mũ của $a$. Vậy $t^nat^{-n} = a^{2^n}$, và phần tử này có độ dài không quá $2n + 1$.

::: proposition prop:wmet-bs-normal (Dạng chuẩn tắc trong BS(1, 2))
Việc cho $a$ ứng với $u \mapsto u + 1$ và $t$ ứng với $u \mapsto 2u$ xác định một đẳng cấu từ $BS(1, 2)$ đến nhóm các ánh xạ $u \mapsto 2^k u + d$ của $\mathbb{R}$ với $k \in \mathbb{Z}$ và $d \in \mathbb{Z}[\frac12]$. Phần tử có ánh xạ $u \mapsto 2^k u + d$ là $t^{-i} a^m t^{i+k}$ với mỗi $i \ge \max(0, -k)$ sao cho $m = 2^i d \in \mathbb{Z}$.
:::

::: proof
Hai ánh xạ đó thỏa hệ thức, vì $2(\frac{u}{2} + 1) = u + 2$. Vậy theo @thm:pres-dyck, chúng cho một đồng cấu $\varphi$. Hệ thức cho $ta = a^2t$ và $at^{-1} = t^{-1}a^2$, và các công thức tương tự cho $a^{-1}$. Với các quy tắc này, ta có thể chuyển mỗi $t^{-1}$ trong một từ sang trái và mỗi $t$ sang phải. Vậy mỗi phần tử có dạng $t^{-i}a^mt^j$ với $i, j \ge 0$. Ánh xạ của nó là $u \mapsto 2^{j-i}u + 2^{-i}m$. Nếu đây là ánh xạ đồng nhất thì $m = 0$ và $i = j$, nên phần tử đó là $1$, và $\varphi$ là đơn ánh. Với $k$ và $d$ cho trước, mỗi $i$ như trong mệnh đề cho đúng ánh xạ này, nên $\varphi$ là toàn ánh.
:::

Nói riêng, $a$ có cấp vô hạn, và $\langle a \rangle$ bị méo, vì $\Delta(2n + 1) \ge 2^n$. Để có một bức tranh, hãy đặt phần tử có ánh xạ $u \mapsto 2^ku + d$ ở độ cao $k$ phía trên điểm $d$ của một đường thẳng. Một cạnh $a$ đi sang phải một đoạn $2^k$, và một cạnh $t$ đi lên một đoạn $1$. Từ quan hệ là biên của một viên gạch với một cạnh $a$ ở trên và hai cạnh $a$ ở dưới. Các phần tử có $d \in 2^k\mathbb{Z}$ tạo thành một tấm gồm các viên gạch (@fig:wmet-bs). Trong toàn bộ phức Cayley, có hai tấm đi lên từ mỗi đường nằm ngang. Mỗi tấm đi lên từ một trong hai dãy đỉnh xen kẽ nhau trên đường đó, nên phức là một cây gồm các tấm như vậy.

::: figure fig:wmet-bs {fig=g17-wmet-bs width=0.95}
Một phần của một tấm trong đồ thị Cayley của $BS(1, 2)$. Các cạnh đi từ $g$ đến $ga$, sang phải, và từ $g$ đến $gt$, lên trên. Phần tử $u \mapsto 2^ku + d$ nằm ở độ cao $k$ phía trên $d$. Đường đi nét đậm đọc $t^4 a t^{-4}$ và đi từ $1$ đến $a^{16}$ trong $9$ bước. Dọc theo đường thẳng dưới cùng, quãng đường này có $16$ bước.
:::

::: check chk:wmet-gallery
1. Tính $x^2 y x^{-2} y^{-1}$ trong nhóm Heisenberg.
2. Tìm độ dài của phần tử $(\{ 1, 4 \}, 0)$ của nhóm người thắp đèn.
3. Ánh xạ nào ứng với $t^{-1}at$ trong $BS(1, 2)$?
4. Nhóm con $\langle t \rangle$ có bị méo trong $BS(1, 2)$ không?
:::
