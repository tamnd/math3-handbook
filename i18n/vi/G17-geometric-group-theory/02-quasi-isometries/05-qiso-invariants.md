---
title: "Những tính chất còn giữ lại"
source: content/G17-geometric-group-theory/02-quasi-isometries/05-qiso-invariants.md
source_hash: "372ae2ee"
translator: agent
reviewed_by: ""
---

Làm thế nào để chứng tỏ hai nhóm không tựa đẳng cự với nhau? Ta cần một tính chất mà một tựa đẳng cự không thể phá hủy.

::: definition def:qiso-invariant (Bất biến tựa đẳng cự)
Một tính chất $P$ của các nhóm hữu hạn sinh là một **bất biến tựa đẳng cự** nếu mỗi nhóm tựa đẳng cự với một nhóm có $P$ thì cũng có $P$.
:::

Tính hữu hạn là một tính chất như vậy: một nhóm là hữu hạn khi và chỉ khi mêtric của nó bị chặn. Theo @prop:qiso-first, một bất biến cũng truyền qua lại giữa một nhóm và các nhóm con chỉ số hữu hạn của nó. Vậy “abel” và “tự do” không phải là các bất biến. Bất biến đáng chú ý đầu tiên nói về các vòng. Để chứng minh nó, ta chuyển một vòng từ nhóm này sang nhóm kia, lấp nó ở đó, rồi chuyển phần lấp trở lại. Quan hệ $\preceq$ so sánh các hàm Dehn, sai khác một hằng số (@def:wmet-dehn-function).

::: theorem thm:qiso-finitely-presented (Phép trình bày hữu hạn và hàm Dehn)
Cho $G$ và $H$ là các nhóm hữu hạn sinh tựa đẳng cự với nhau. Nếu $H$ có trình bày hữu hạn, thì $G$ cũng vậy. Khi đó, với hai phép trình bày hữu hạn bất kỳ của $G$ và của $H$, các hàm Dehn thỏa mãn $\delta_G \preceq \delta_H$ và $\delta_H \preceq \delta_G$.
:::

::: proof
Cho $S$ là một tập phần tử sinh hữu hạn của $G$, và cho $\langle T \mid Q \rangle$ là một phép trình bày hữu hạn của $H$. Cho $f \colon G \to H$ là một tựa đẳng cự với tựa nghịch đảo $h$. Có một số nguyên $K \geq 1$ sao cho $f$ và $h$ ánh xạ các đỉnh kề nhau trong các đồ thị Cayley đến các điểm cách nhau không quá $K$, và $d(h(f(x)), x) \leq K$ với mọi $x \in G$. Với mỗi cạnh từ $x$ đến $y$ trong $\mathrm{Cay}(G, S)$, chọn một đường đi ngắn nhất từ $f(x)$ đến $f(y)$, và lấy đường đi ngược lại của nó cho cạnh từ $y$ đến $x$. Vậy $f$ chuyển mỗi đường đi có độ dài $n$ thành một đường đi có độ dài không quá $Kn$, và ta viết $f_*$ cho ánh xạ này trên các đường đi. Tương tự, $h$ cho một ánh xạ $h_*$ từ các đường đi trong $\mathrm{Cay}(H, T)$ đến các đường đi trong $\mathrm{Cay}(G, S)$. Một bước đi rồi quay lại được chuyển thành một đường đi rồi quay lại trên chính nó.

Cho $\rho \geq 1$ không nhỏ hơn độ dài của mỗi từ trong $Q$, và đặt $M = \max(K\rho, K^2 + 2K + 1)$. Đặt $R$ là tập hữu hạn gồm mọi từ trong $S$ có độ dài không quá $M$ và bằng $1$ trong $G$. Ta khẳng định điều sau. Cho $w$ là một từ trong $S$ có độ dài $n$ với $w = 1$ trong $G$. Khi đó, trong nhóm tự do trên $S$, từ $w$ là một tích của không quá $\delta_H(Kn) + n$ liên hợp của các phần tử của $R$ và nghịch đảo của chúng.

*Lấp vòng.* Cho $x_0 = 1, x_1, \dots, x_n = 1$ là các đỉnh của đường đi khép kín của $w$. Ảnh của nó qua $f_*$ là một đường đi khép kín bắt đầu tại $f(1)$ và đọc một từ $v$ có độ dài không quá $Kn$. Vì $v = 1$ trong $H$, có $N \leq \delta_H(Kn)$, các từ $p_i$ và các $q_i \in Q \cup Q^{-1}$ sao cho $v = \prod_{i=1}^N p_i q_i p_i^{-1}$ trong nhóm tự do trên $T$. Hãy áp dụng $h_*$ cho đường đi từ $f(1)$ đọc vế phải. Mỗi phần $q_i$ trở thành một đường đi khép kín có độ dài không quá $K\rho$, nên nó đọc một phần tử của $R$. Phần $p_i^{-1}$ chạy ngược lại trên đường đi của $p_i$. Hai vế chỉ khác nhau ở các bước đi rồi quay lại, nên $h_*$ cho cùng một phần tử của nhóm tự do trên $S$ với cả hai vế. Gọi $w'$ là từ mà ảnh của đường đi khép kín qua $h_* f_*$ đọc. Khi đó $w'$ là một tích của $N$ liên hợp của các phần tử của $R$.

*So sánh.* Cho $c_j$ là từ của một đường đi ngắn nhất từ $x_j$ đến $h(f(x_j))$, với $c_n = c_0$. Từ này có độ dài không quá $K$. Cho $s_j$ là chữ cái của $w$ từ $x_{j-1}$ đến $x_j$, và cho $e_j$ là từ của ảnh của cạnh này qua $h_*f_*$. Từ $e_j$ có độ dài không quá $K^2$. Khi đó $r_j = s_j c_j e_j^{-1} c_{j-1}^{-1}$ đọc một đường đi khép kín có độ dài không quá $1 + K + K^2 + K$, nên $r_j \in R$. Ta được
$$ w = s_1 \cdots s_n = \prod_{j=1}^n r_j \, c_{j-1} e_j c_j^{-1} . $$ {#eq:qiso-ladder}
Hãy chuyển mọi $r_j$ sang trái. Chúng trở thành các liên hợp, và phần còn lại là $c_0 e_1 \cdots e_n c_n^{-1} = c_0 w' c_0^{-1}$. Điều này chứng minh khẳng định trên.

Vậy $\langle S \mid R \rangle$ là một phép trình bày hữu hạn của $G$ với $\delta_G(n) \leq \delta_H(Kn) + n$, và $\delta_G \preceq \delta_H$. Bây giờ $G$ cũng có trình bày hữu hạn, nên ta có thể đổi chỗ hai nhóm. Với các phép trình bày hữu hạn khác, hãy dùng @prop:wmet-dehn-invariant.
:::

::: example ex:qiso-free-plane (Nhóm tự do và mặt phẳng)
Nhóm tự do $F_2 = \langle a, b \mid \varnothing \rangle$ có hàm Dehn bằng $0$. Nhóm $\mathbb{Z}^2$ có $\delta(4n) \geq n^2$ theo @prop:wmet-area-square, và hàm này không thỏa mãn quan hệ $\preceq 0$. Vậy $\mathbb{Z}^2$ không tựa đẳng cự với $F_2$, và tương tự cũng không tựa đẳng cự với $\mathbb{Z}$.
:::

Bảng sau liệt kê các bất biến của cuốn sách này, mỗi bất biến cùng với hai nhóm mà nó phân biệt được.

| Bất biến | Hai nhóm | Chứng minh |
| --- | --- | --- |
| có trình bày hữu hạn | $F_2$ và nhóm người thắp đèn | mục này; Chương 6 cho ví dụ |
| sự tăng trưởng của hàm Dehn | $F_2$ và $\mathbb{Z}^2$ | mục này |
| số chiều $n$ của $\mathbb{Z}^n$ | $\mathbb{Z}^2$ và $\mathbb{Z}^3$ | @sec:qiso-cones |
| sự tăng trưởng của các hình cầu | $\mathbb{Z}^3$ và $H(\mathbb{Z})$ | Chương 3 |
| là nhóm hyperbolic | $\pi_1(M_2)$ và $\mathbb{Z}^2$ | Chương 4 |
| số đầu | $F_2$ và $\pi_1(M_2)$ | Chương 5 |
| là nhóm amenable | $F_2$ và $BS(1, 2)$ | Chương 7 |

## Tựa đẳng cự, nhưng không thông ước

Các nhóm thông ước với nhau thì tựa đẳng cự với nhau. Điều ngược lại không đúng. Với một nhóm hữu hạn $F$, cho $F \wr \mathbb{Z}$ là tập các cặp $(\varphi, p)$, trong đó $p \in \mathbb{Z}$ và $\varphi \colon \mathbb{Z} \to F$ chỉ có $\varphi(m) \neq 1$ với hữu hạn $m$. Tích là
$$ (\varphi, p)(\psi, q) = (\varphi \cdot \psi_p, \; p + q) \qquad \text{với } \psi_p(m) = \psi(m - p) . $$ {#eq:qiso-wreath}
Đây là [[wreath-product|tích vòng hoa]]. Với $F = \mathbb{Z}/2$, nó là nhóm người thắp đèn (@def:wmet-lamplighter). Bước $t = (1, 1)$ và các phần tử $(\varphi, 0)$ với $\varphi(m) = 1$ với mọi $m \neq 0$ sinh ra nhóm này.

::: proposition prop:qiso-wreath (Hai nhóm có cùng một đồ thị Cayley)
Các nhóm $\mathbb{Z}/60 \wr \mathbb{Z}$ và $A_5 \wr \mathbb{Z}$ tựa đẳng cự với nhau, nhưng không thông ước với nhau.
:::

::: proof
Trong $F \wr \mathbb{Z}$, phép nhân bên phải với $t^{\pm 1}$ đổi $p$ thành $p \pm 1$. Phép nhân bên phải với các phần tử sinh khác đổi giá trị $\varphi(p)$ thành từng phần tử khác của $F$. Điều này không dùng đến phép nhân của $F$. Cả $\mathbb{Z}/60$ và $A_5$ đều có $60$ phần tử. Một song ánh $\beta$ giữa chúng với $\beta(1) = 1$ cho song ánh $(\varphi, p) \mapsto (\beta \circ \varphi, p)$, và song ánh này giữ quan hệ kề nhau theo cả hai chiều. Vậy nó là một phép đẳng cự giữa các mêtric từ.

Nhóm $\mathbb{Z}/60 \wr \mathbb{Z}$ có nhóm con chuẩn tắc abel gồm mọi $(\varphi, 0)$ với thương $\mathbb{Z}$, nên nó giải được, và các nhóm con của nó cũng vậy. Ta chứng tỏ rằng mỗi nhóm con $K$ chỉ số hữu hạn trong $G = A_5 \wr \mathbb{Z}$ chứa một bản sao của $A_5$, là một nhóm không giải được. Bằng cách thay $K$ bằng một nhóm con nhỏ hơn, ta có thể giả sử $K$ là chuẩn tắc. Cho $A_m \cong A_5$ là nhóm con gồm mọi $(\varphi, 0)$ với $\varphi = 1$ bên ngoài $m$. Vì $A_5$ là nhóm đơn (@thm:alt-a5-simple), $A_m \cap K$ là $1$ hoặc $A_m$. Giả sử nó là $1$ với mỗi $m$. Khi đó $G \to G/K$ là đơn ánh trên mỗi $A_m$. Nhóm hữu hạn $G/K$ chỉ có hữu hạn nhóm con, nên $A_m$ và $A_l$ có cùng một ảnh với $m \neq l$ nào đó. Các phần tử của $A_m$ giao hoán với các phần tử của $A_l$, nên ảnh này là abel. Đây là một mâu thuẫn.
:::

Vậy “có một nhóm con giải được chỉ số hữu hạn” không phải là một bất biến [@dyubina2000].

::: check chk:qiso-invariants
1. Tính chất “có một phần tử cấp $2$” có phải là một bất biến tựa đẳng cự không?
2. Trong chứng minh của @thm:qiso-finitely-presented, hãy lấy $G = H$ và $f = h = \operatorname{id}$, với cùng một tập phần tử sinh. Bạn được $K$, $M$ và $R$ nào?
3. Trong đồ thị Cayley của $A_5 \wr \mathbb{Z}$ mà chứng minh dùng, một đỉnh có bao nhiêu đỉnh kề?
:::
