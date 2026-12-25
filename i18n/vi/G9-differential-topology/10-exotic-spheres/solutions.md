---
title: "Lời giải"
source: content/G9-differential-topology/10-exotic-spheres/solutions.md
source_hash: "01950563"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:exot-opening
1. Hãy lấy một tập bản đồ của $M$ và hợp thành mỗi bản đồ với $g^{-1}$. Các phép đổi bản đồ trên $S^7$ là $(x_2 g^{-1})(x_1 g^{-1})^{-1} = x_2 x_1^{-1}$. Đó là các phép đổi bản đồ của $M$, nên chúng trơn.
2. Không có số nào. Cả ba số đều đến từ đồng điều và tích cup. Các đa tạp đồng phôi có cùng các giá trị đó.
3. Ta dán dọc theo một đồng phôi giữa các biên. Các điểm ở phần trong của $W$ và $D^8$ có các lân cận là tập mở của $\mathbb{R}^8$. Tại một điểm của mối nối, hai nửa không gian được dán dọc theo một đồng phôi giữa các biên của chúng. Hãy mở rộng đồng phôi này lên một nửa không gian như một tích. Vậy điểm đó có một lân cận đồng phôi với một tập mở của $\mathbb{R}^8$.
:::

::: answer chk:exot-bundles
1. Phép dán là $(u, v) \sim (u/|u|^2, \, vu/|u|)$. Liên hợp của $vu$ là $\bar{u}\bar{v}$. Vậy $(u, v) \mapsto (\bar{u}, \bar{v})$ trong cả hai bản đồ là một vi phôi từ $M_{0,1}$ đến $M_{1,0}$, và $M_{1,0} \cong S^7$ theo @ex:exot-hopf.
2. Với $h + j = \pm 2$.
3. Bậc của $u \mapsto u^{h+j}$ là một bậc trên mặt cầu đơn vị. Giao của hai phần là $|u| = 1$, và ở đó mẫu số trong @eq:exot-gluing là $1$.
4. Khi đó $u^hvu^j = u^{h+j}v$, và chỉ có $h + j$ là đáng kể.
:::

::: answer chk:exot-reeb
1. Ta có $u' = 2/4 = \frac12$ và $v' = \mathbf{i}$, vì $u$ là số thực và giao hoán với $v$. Vậy $u'' = \frac12 \mathbf{i}^{-1} = -\frac12\mathbf{i}$. Cả hai phần thực đều là $0$, và $f = 0$ trong cả hai công thức.
2. Với $h + j = 2$, ta được $u'' = u^{h-1}v^{-1}u^{-h}$. Phần thực của nó là $\operatorname{Re}(v^{-1}u^{-1})$, và số này không phải là $\operatorname{Re}(v)/|u|$. Các lũy thừa của $u$ không khử nhau. Phương pháp này phải thất bại, vì một hàm Morse có hai điểm tới hạn sẽ làm cho $M_{h,j}$ là một mặt cầu, trong khi $H_3 = \mathbb{Z}/2$.
3. Mức $f = 0$. Mức này còn chứa thớ $u'' = 0$.
:::

::: answer chk:exot-invariant
1. Với $M_{3,-2}$, ta có $k = 5$ và $\ell = 24 \equiv 3$. Với $M_{4,-3}$, ta có $k = 7$ và $\ell = 48 \equiv 6$. Cả hai đều là các mặt cầu lạ.
2. Đa tạp $N$ phải trơn. Chỉ với một đa tạp trơn đóng, ta mới có phân thớ tiếp xúc và phương trình @eq:exot-signature-theorem với một số nguyên $p_2[N]$.
3. Ta có $\sigma = -1$ và $p_1^2 = -36$. Vậy $\ell = -72 + 1 = -71 \equiv -1 \equiv 6$ modulo $7$.
4. Tích $p_1 \smile p_1$ nằm trong $H^8(W)$, và nhóm này là $0$ nếu $W$ liên thông và có biên. Để được một số, $p_1$ phải đến từ $H^4(W, \partial W)$ theo đúng một cách.
:::

::: answer chk:exot-plumbing
1. Ma trận là $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ với định thức $3$. Dãy khớp của cặp cho thấy $H_3(\partial W)$ là đối hạt nhân, tức là $\mathbb{Z}/3$.
2. Xét một vòng đi qua các phân thớ dọc theo chu trình, từ hình vuông này đến hình vuông kia. Vòng này không co rút được. Hãy co mỗi phân thớ về một điểm của đáy và co mỗi hình vuông về một cạnh. Ta được một ánh xạ từ $W$ đến đồ thị biến vòng này thành chu trình đó.
3. Số Euler của $\varepsilon^4$ là $0$. Vậy ma trận có $0$ trên đường chéo. Nó chẵn và có ký số $0$, nên phần 1 sai, và $\ell(\partial W) = 0$, nên phần 4 sai. Phần 2 vẫn đúng. Phần 3 cũng vẫn đúng, vì định thức của ma trận này lại là $1$.
:::

::: answer chk:exot-group
1. Ta có $[\Sigma] = [-\Sigma] = -[\Sigma]$, nên $2[\Sigma] = 0$. Khi đó $2\ell(\Sigma) = 0$ trong $\mathbb{Z}/7$, và $\ell(\Sigma) = 0$.
2. Cung phải có đối chiều ít nhất là $3$ trong $W$. Nếu không thì phần bù của nó không nhất thiết đơn liên. Mặt cầu $S^{n-1}$ phải liên thông, và @exr:hcob-minus-disc cần $n \geq 3$.
3. Ta có $1 + 6 \equiv 0$ modulo $7$. Số $\ell$ không quyết định được điều gì. Theo @eq:exot-mu-bundle, tổng này có $28\mu = 1 + 6 = 7 \neq 0$, nên nó là một mặt cầu lạ.
4. Cho $\Psi$ là một mở rộng của $\psi$. Hãy ánh xạ đĩa thứ nhất của $\Sigma_{\varphi\psi}$ đến đĩa thứ nhất của $\Sigma_\varphi$ bằng $\Psi$, và đĩa thứ hai đến đĩa thứ hai bằng ánh xạ đồng nhất. Một điểm biên $x$ đi đến $\psi(x)$, và điểm này được đồng nhất với $\varphi(\psi(x))$. Vậy hai ánh xạ khớp với nhau, và phần 2 của @prop:tubn-isotopic-gluing cho một vi phôi.
:::

::: answer chk:exot-table
1. Với $k = 3$: $2^4 (2^5 - 1) \cdot 2 = 16 \cdot 31 \cdot 2 = 992$.
2. Số $h(h-1)/2$ là $0, 1, 3, 6$ với $h = 1, 2, 3, 4$. Chỉ có $M_{1,0}$.
3. Ta có $28\mu = 7 \cdot 6/2 = 21 \neq 0$. Vậy nó là một mặt cầu lạ, dù $\ell$ không thấy được điều đó.
4. Các số là $3$ và $1$. Vậy $[M_{3,-2}] = 3[M_{2,-1}]$.
:::

::: answer chk:exot-computing
1. Ở đây $k = 9$, $p_1^2 = 324$, $\sigma = 1$. Vậy $\ell = 647 \equiv 3$ modulo $7$ và $28\mu = 320/32 = 10$. Đúng là $10 \equiv 3$ modulo $7$.
2. Ta có $4k^2 - 4 = 4(k-1)(k+1)$, và $k - 1$ và $k + 1$ là hai số chẵn liên tiếp. Một trong hai số này chia hết cho $4$. Vậy tích chia hết cho $32$.
3. Kết quả đúng với $k = 2$ và $k = 4$, khi tử số là $1$. Với $k = 3$, người bạn đó được $16 \cdot 31 = 496$. Tử số $2$ bị thiếu, và cấp đúng là $992$.
:::

::: answer chk:exot-g28-link
1. Theo @thm:hcob-disc, $P \cong D^8$, nên $\Sigma \cong S^7$. Một phẫu thuật ở phần trong của $W$ không làm thay đổi ký số. Để thấy điều này, hãy dán cùng một $-W$ vào $W$ và vào đa tạp mới. Vết của phẫu thuật là một cobordism giữa hai đa tạp đóng thu được. Nhưng $\sigma(P) = 0$.
:::

## Bài tập

::: solution exr:exot-zero-bundle
Với $h = j = 0$, phép dán là $(u, v) \sim (u/|u|^2, v)$. Vậy $M_{0,0} = S^4 \times S^3$. Mọi nhóm đều tự do, và định lý Künneth cho $H_k = \mathbb{Z}$ với $k = 0, 3, 4, 7$ và $0$ với các $k$ khác. Đây là @eq:exot-homology với $h + j = 0$, vì $\mathbb{Z}/0 = \mathbb{Z}$. Những đa tạp có cùng các nhóm này chính là các $M_{h,-h}$.
:::

::: solution exr:exot-seven-values
Với $k = 2h - 1$, các số $k^2 - 1$ là $0, 8, 24, 48, 80, 120, 168$. Modulo $7$, ta được
$$ 0, \ 1, \ 3, \ 6, \ 3, \ 1, \ 0 . $$
Vậy $M_{h,1-h}$ là một mặt cầu lạ với $h = 2, 3, 4, 5, 6$. Với $h = 1$, nó là $S^7$. Với $h = 7$, số $\ell$ không cho câu trả lời nào. Trong @sec:exot-table, ta thấy rằng $M_{7,-6}$ cũng là một mặt cầu lạ.
:::

::: solution exr:exot-chain-determinant
Gọi $d_m$ là định thức. Ma trận có $2$ trên đường chéo và $1$ ở bên cạnh đường chéo. Hãy khai triển theo hàng cuối cùng: $d_m = 2d_{m-1} - d_{m-2}$, với $d_0 = 1$ và $d_1 = 2$. Dãy $m + 1$ thỏa mãn điều này.

Như trong chứng minh của @prop:exot-e8-plumbing, $H^4(\partial W)$ là đối hạt nhân của $J$, và ma trận của ánh xạ này là ma trận $A$ của phép dán ống. Theo tính đối ngẫu, $H_3(\partial W) \cong \mathbb{Z}^m / A\mathbb{Z}^m$, một nhóm có cấp $m + 1$. Nhóm này là nhóm cyclic. Thật vậy, gọi $a_1, \dots, a_m$ là các lớp của cơ sở. Khi đó các cột cho $2a_1 + a_2 = 0$ và $a_{i-1} + 2a_i + a_{i+1} = 0$. Vậy $a_1$ sinh ra mọi phần tử. Do đó $H_3(\partial W) \cong \mathbb{Z}/(m+1)$, và biên không bao giờ là một mặt cầu đồng điều khi $m \geq 1$.
:::

::: solution exr:exot-standard-classes
Điều kiện $h(h-1)/2 \equiv 0$ modulo $28$ có nghĩa là $56 = 8 \cdot 7$ là ước của $h(h - 1)$. Các số $h$ và $h - 1$ không có ước chung nào. Vậy $8$ là ước của một trong hai số, và $7$ cũng là ước của một trong hai số. Ta được bốn trường hợp modulo $56$:

- với $h \equiv 0$ modulo $8$ và modulo $7$: $h \equiv 0$;
- với $h \equiv 1$ modulo $8$ và modulo $7$: $h \equiv 1$;
- với $h \equiv 0$ modulo $8$ và $h \equiv 1$ modulo $7$: $h \equiv 8$;
- với $h \equiv 1$ modulo $8$ và $h \equiv 0$ modulo $7$: $h \equiv 49$.

Theo @thm:exot-eells-kuiper, số $h > 1$ nhỏ nhất là $8$. Vậy $M_{8,-7}$ vi phôi với $S^7$, mặc dù phân thớ này không đẳng cấu với phân thớ của $M_{1,0}$: ở đây $p_1 = \pm 30\iota$.
:::

::: solution exr:exot-mirror-bundle
1. Phép liên hợp bảo toàn phép nhân sai khác thứ tự, $\overline{xy} = \bar{y}\bar{x}$, nhưng ta chỉ lấy liên hợp của $u$. Với $u \neq 0$, ta có $\bar{u} = |u|^2u^{-1}$. Vậy $\bar{u}^{-h} = |u|^{-2h}u^h$, và
$$ \frac{\bar{u}^{-h} \, v \, \bar{u}^{-j}}{|u|^{-h-j}} = \frac{u^h v u^j}{|u|^{h+j}} = v' . $$
Vế trái là tọa độ thứ hai của ảnh trong $M_{-h,-j}$. Tọa độ thứ nhất là $\bar{u}/|u|^2 = \overline{u'}$. Vậy trong bản đồ thứ hai, ánh xạ là $(u', v') \mapsto (\overline{u'}, v')$, và nó trơn ở đó. Nó là nghịch đảo của chính nó. Phép liên hợp của $\mathbb{R}^4$ đổi dấu ba tọa độ. Vậy ánh xạ $(u, v) \mapsto (\bar{u}, v)$ đảo ngược định hướng của bản đồ thứ nhất, và do đó đảo ngược định hướng của cả đa tạp liên thông này.
2. Liên hợp của $v' = u^hvu^j/|u|^{h+j}$ là $\bar{u}^j\bar{v}\bar{u}^h/|u|^{h+j} = u^{-j}\bar{v}u^{-h}/|u|^{-h-j}$. Vậy đa tạp đích là $M_{-j,-h}$, và trong bản đồ thứ hai, ánh xạ là $(u', v') \mapsto (u', \overline{v'})$. Trên $S^3$, ánh xạ $v \mapsto \bar{v}$ có bậc $-1$. Vậy định hướng lại bị đảo ngược.
3. Hãy hợp thành hai ánh xạ. Trước hết là $M_{h,j} \to M_{-h,-j}$, rồi phần 2 với các số $-h$ và $-j$ cho $M_{-h,-j} \to M_{j,h}$. Hợp thành này bảo toàn định hướng, và với $j = 1 - h$, đó là điều cần chứng minh. Số $k = h - j$ trở thành $-k$, và $k^2 - 1$ không thay đổi. Điều này phù hợp với phần 1 của @thm:exot-milnor-invariant.
:::

::: solution exr:exot-euler-number
Mọi $c_i$ đều là số thực, nên mọi nhân tử giao hoán với nhau và với $u$.

1. Lát cắt là $v' = u^h s(u) u^j/|u|^e = s(u)u^e/|u|^e$. Với $u = u'/|u'|^2$, ta có $\bar{u} = (u')^{-1}$, nên $\bar{u} - c_i = (u')^{-1}(1 - c_iu')$, và $u^e = |u'|^{-2e}(u')^e$. Ta cũng có $|u|^{-e} = |u'|^e$ và $(1 + |u|^2)^{-e/2} = |u'|^e(1 + |u'|^2)^{-e/2}$. Mọi lũy thừa của $u'$ và $|u'|$ khử nhau, và ta được
$$ v' = \frac{(1 - c_1u') \cdots (1 - c_eu')}{(1 + |u'|^2)^{e/2}} . $$
Biểu thức này trơn với mọi $u'$, và với $u' = 0$, nó là $1$.
2. Trong $\mathbb{H}$, một tích chỉ là $0$ khi có một nhân tử là $0$. Vậy các không điểm là $u = c_1, \dots, c_e$. Đạo hàm tại $c_i$ là $w \mapsto r\bar{w}$, trong đó $r \neq 0$ là một số thực: tích của mọi $c_i - c_l$ với $l \neq i$, chia cho một số dương. Như một ánh xạ của $\mathbb{R}^4$, nó có định thức $-r^4 < 0$. Vậy mọi không điểm đều không suy biến và có dấu $-1$. Theo @eq:oint-euler-zeros, số Euler là $-e$, nếu $S^4$ có định hướng của tọa độ $u$ và thớ có định hướng của $v$. Ánh xạ $u \mapsto u/|u|^2$ đảo ngược định hướng của $\mathbb{R}^4$. Vậy với định hướng của $S^4$ theo $u'$, số Euler là $+(h + j)$.
3. Với $e = -m < 0$, hãy lấy $v = (u - c_1) \cdots (u - c_m)/(1 + |u|^2)^{m/2}$. Cùng phép tính đó, với $u^{-1} = \overline{u'}$, cho $v' = (1 - c_1\overline{u'}) \cdots (1 - c_m\overline{u'})/(1 + |u'|^2)^{m/2}$. Các đạo hàm tại các không điểm là $w \mapsto rw$ với định thức $r^4 > 0$. Vậy với định hướng theo $u$, số Euler là $m = -e$, như trước. Với $e = 0$, lát cắt $v = 1$, $v' = 1$ không có không điểm nào.
:::

::: solution exr:exot-tree-boundary
*Các mảnh.* Gọi $S(E_i)$ là phân thớ các mặt cầu đơn vị của phân thớ thứ $i$. Nó là hợp của hai bản sao của $D^m \times S^{m-1}$ với giao là $S^{m-1} \times S^{m-1}$. Với $m \geq 3$, hai phần này đơn liên và giao thì liên thông đường. Vậy $S(E_i)$ đơn liên. Cho đỉnh này có $d$ cạnh, và gọi $B_i$ là $S(E_i)$ bỏ đi các phần mở trên $d$ đĩa. Phần trên một đĩa co về thớ trên tâm của đĩa. Vậy sai khác một tương đương đồng luân, $B_i$ là $S(E_i)$ bỏ đi $d$ thớ. Một thớ có đối chiều $m \geq 3$. Theo phần 2 của @prop:trnv-complement, $B_i$ đơn liên.

*Hợp của chúng.* Biên $\partial W$ là hợp của mọi $B_i$. Với mỗi cạnh, hai mảnh được dán dọc theo tập nằm trên biên của đĩa, tức là $S^{m-1} \times S^{m-1}$. Tập này liên thông đường. Hãy thêm các mảnh theo thứ tự của cây. Mỗi mảnh mới gặp hợp của các mảnh trước trong đúng một tập như thế. Theo @thm:svk-van-kampen, với các vành cổ, mỗi bước cho một không gian đơn liên.

*Trường hợp $m = 2$.* Các phần $D^2 \times S^1$ không đơn liên. Một thớ chỉ có đối chiều $2$. Với một đỉnh mang $TS^2$, biên là tập mọi vectơ đơn vị tiếp xúc với $S^2$. Đó là $SO(3)$, và nhóm cơ bản của nó có hai phần tử (@thm:lgp-su2-so3).
:::

::: solution exr:exot-times-line
Mặt cầu $\Sigma$ đồng phôi với $S^7$, nên hai tích đồng phôi với nhau. Cho $F \colon \Sigma \times \mathbb{R} \to S^7 \times \mathbb{R}$ là một vi phôi.

*Mảnh ở giữa.* Tập $\Sigma_0 = F(\Sigma \times 0)$ là compact. Hãy chọn $a$ sao cho tập này nằm trong $S^7 \times (-a, a)$. Phần bù của $\Sigma_0$ có hai thành phần $F(\Sigma \times (0, \infty))$ và $F(\Sigma \times (-\infty, 0))$. Các tập liên thông $S^7 \times [a, \infty)$ và $S^7 \times (-\infty, -a]$ không gặp $\Sigma_0$. Vậy mỗi tập nằm trong một thành phần. Giả sử cả hai nằm trong cùng một thành phần. Khi đó bao đóng của thành phần kia sẽ là một tập con đóng của $S^7 \times [-a, a]$ và do đó là compact. Nhưng $\Sigma \times [0, \infty)$ không compact. Sau khi đổi dấu trong $\mathbb{R}$ nếu cần, ta có $S^7 \times [a, \infty) \subset F(\Sigma \times (0, \infty))$. Đặt
$$ U = F(\Sigma \times [0, \infty)) , \qquad W = U \cap \bigl( S^7 \times (-\infty, a] \bigr) . $$
Tập $W$ là một tập con đóng của $S^7 \times [-a, a]$. Vậy nó là một đa tạp compact có biên $\Sigma_0 \sqcup (S^7 \times a)$.

*Nó là một h-cobordism.* Tập $U$ là hợp của $W$ và $S^7 \times [a, \infty)$. Hãy đẩy phần thứ hai về $S^7 \times a$. Vậy $W$ là một co rút biến dạng của $U$. Phép bao hàm $\Sigma_0 \to U$ là một tương đương đồng luân, nên $\Sigma_0 \to W$ cũng vậy. Do đó $W$ đơn liên và $H_*(W, \Sigma_0) = 0$. Theo @prop:hcob-homology-form, $W$ là một h-cobordism.

*Kết thúc.* Theo phần 1 của @cor:hcob-diffeomorphic, $\Sigma \cong \Sigma_0 \cong S^7$. Đây là một mâu thuẫn.
:::

::: solution exr:exot-codimension-one
*Từ 1 đến 3.* Mặt cầu $S^n$ là xích đạo của $S^{n+1}$.

*Từ 3 đến 2.* Cho $\Sigma \subset S^{n+1}$ là đa tạp con. Hai bước đầu tiên trong lời giải của @exr:hcob-schoenflies chỉ dùng việc siêu mặt đơn liên. Vậy $\Sigma$ cắt $S^{n+1}$ thành hai phần. Bao đóng $P$ và $P'$ của chúng là compact, đơn liên và có biên $\Sigma$. Bước thứ ba chỉ dùng việc siêu mặt có đồng điều của $S^n$. Vậy $P$ có đồng điều của một điểm.

*Từ 2 đến 1.* Cho $\Sigma = \partial P$. Khi đó $P$ có số chiều $n + 1 \geq 6$, và $P$ cùng với $\partial P$ đơn liên. Theo @thm:hcob-disc, $P \cong D^{n+1}$. Vậy $\Sigma \cong S^n$.

Một siêu mặt trong $\mathbb{R}^{n+1}$ cũng là một siêu mặt trong $S^{n+1} = \mathbb{R}^{n+1} \cup \{\infty\}$. Vậy không có mặt cầu lạ nào là một siêu mặt như thế.
:::

::: solution exr:exot-other-functions
1. Theo @eq:exot-gluing với $h + j = -1$, ta có $u' = u/|u|^2$ và $v' = |u| \, u^hvu^j$. Vậy
$$ u'' = v'u' = \frac{u^h v u^{j+1}}{|u|} = \frac{u^h v u^{-h}}{|u|} . $$
Do đó $\operatorname{Re}(u'') = \operatorname{Re}(v)/|u|$ và $|u''| = 1/|u|$. Như trong @eq:exot-function-second, $f = \operatorname{Re}(u'')/\sqrt{1 + |u''|^2}$. Ánh xạ $(u', v') \mapsto (v'u', v')$ là một vi phôi của $\mathbb{H} \times S^3$ với ánh xạ ngược $(u'', v') \mapsto ((v')^{-1}u'', v')$. Vậy $f$ trơn trong bản đồ thứ hai. Theo @eq:exot-no-critical, nó không có điểm tới hạn nào ở đó. Trong bản đồ thứ nhất, hàm này giống như trong @thm:exot-topological-sphere. Vậy các điểm tới hạn là $(0, 1)$ với giá trị $1$ và chỉ số $7$, và $(0, -1)$ với giá trị $-1$ và chỉ số $0$.
2. Hãy giải @eq:exot-gluing theo $u$ và $v$. Ta được $u = u'/|u'|^2$, và
$$ v = |u|^{h+j}u^{-h}v'u^{-j} = \frac{(u')^{-h}v'(u')^{-j}}{|u'|^{-h-j}} . $$
Vậy nếu ta đổi tên hai bản đồ cho nhau thì $M_{h,j}$ trở thành $M_{-h,-j}$. Với $h + j = 1$, các số mới có tổng $-1$, và $g$ là hàm của phần 1. Các điểm tới hạn của nó là $u' = 0$, $v' = \pm 1$. Chúng không suy biến và có các chỉ số $7$ và $0$. Trên $S^7 = M_{1,0}$, đây là hàm $\operatorname{Re}(a)$, còn $f$ là $\operatorname{Re}(b)$.
:::

::: solution exr:exot-e8-minors
1. Hãy bắt đầu ở đầu mút của nhánh có $q$ đỉnh, đi đến đỉnh ở giữa rồi đi dọc theo nhánh có hai đỉnh. Đây là một đồ thị đường đi có $q + 3$ đỉnh, và đỉnh ở giữa có số thứ tự $q + 1$. Đỉnh duy nhất của nhánh thứ nhất là đỉnh cuối cùng. Theo @exr:exot-chain-determinant, $q + 3$ định thức con chính đầu tiên là $2, 3, \dots, q + 4$. Với định thức cuối cùng, hãy khai triển theo hàng cuối cùng. Hàng này có phần tử $1$ ở cột $q + 1$ và $2$ ở cuối:
$$ \det A_q = 2(q + 4) - \det C . $$
Ở đây $C$ là ma trận của đồ thị đường đi bỏ đi đỉnh $q + 1$. Nó tách thành hai đồ thị đường đi có $q$ và có $2$ đỉnh. Vậy $\det C = 3(q + 1)$, và $\det A_q = 2q + 8 - 3q - 3 = 5 - q$.
2. Với $q = 4$, các định thức con chính là $2, 3, 4, 5, 6, 7, 8, 1$. Tất cả đều dương, nên ma trận xác định dương theo tiêu chuẩn các định thức con chính, và ký số là $8$.
3. Với $q = 6$, có mười đỉnh. Các định thức con chính là $2, 3, \dots, 10, -1$. Chín số đầu tiên cho thấy dạng này xác định dương trên một không gian con có số chiều $9$. Định thức âm, nên có một hướng âm. Ký số là $9 - 1 = 8$. Định thức là $-1$, nên chứng minh của @prop:exot-e8-plumbing vẫn dùng được: biên $\Sigma$ là một mặt cầu đồng luân, $p_1 = 0$ và $\ell = -8 \equiv 6$. Ngoài ra, $28\mu(\Sigma) = -4 \cdot 8/32 = -1$, là số của $\Sigma_E$. Theo @thm:exot-eells-kuiper, $\Sigma \cong \Sigma_E$ qua một ánh xạ bảo toàn định hướng.
:::

::: solution exr:exot-seven-classes
1. Gọi $\Sigma_r$ là tổng liên thông của $r$ bản sao của $M_{2,-1}$, với $r = 0, 1, \dots, 6$, trong đó $\Sigma_0 = S^7$. Theo @thm:exot-milnor-invariant, $\ell(\Sigma_r) = r$ trong $\mathbb{Z}/7$. Vậy bảy số này khác nhau, và giữa hai mặt cầu trong số đó không có vi phôi nào bảo toàn định hướng.
2. Hãy lấy $\Sigma_0, \Sigma_1, \Sigma_2, \Sigma_3$. Một vi phôi giữa $\Sigma_r$ và $\Sigma_s$ cho $r \equiv s$ hoặc $r \equiv -s$ modulo $7$. Với $r$ và $s$ khác nhau nằm giữa $0$ và $3$, điều này không thể xảy ra, vì $0 < r + s < 7$. Cả bốn đều là các mặt cầu đồng luân, nên theo @thm:hcob-poincare, chúng đồng phôi với $S^7$. Hãy chuyển các tập bản đồ của chúng sang $S^7$ bằng các đồng phôi.
:::

::: solution exr:exot-minus-point
Cho $f \colon D^n \to \Sigma$ là một phép nhúng với $f(\mathbf{0}) = p$. Hãy chọn một vi phôi $\alpha \colon (0, 1] \to (\frac12, 1]$ là ánh xạ đồng nhất ở gần $1$. Xét ánh xạ $f(\rho u) \mapsto f(\alpha(\rho)u)$ với $0 < \rho \leq 1$, và là ánh xạ đồng nhất ở ngoài $f(D^n)$. Đó là một vi phôi từ $\Sigma \setminus \{p\}$ đến $\Sigma \setminus f(\frac12D^n)$. Tập thứ hai là phần trong của đa tạp compact $\Sigma \setminus f(\frac12 \operatorname{int} D^n)$. Theo phần 1 của @thm:hcob-poincare, đa tạp này vi phôi với $D^n$. Một vi phôi ánh xạ phần trong đến phần trong. Vậy $\Sigma \setminus \{p\} \cong \operatorname{int} D^n \cong \mathbb{R}^n$.

Điều lạ chỉ là cách mà điểm $p$ được thêm vào. Một bản đồ quanh $p$ cho biết những hàm nào trên $\mathbb{R}^7$ là trơn tại vô cực. Với $S^7$, đó là các hàm trơn theo $x/|x|^2$. Với một mặt cầu lạ, đó là các hàm khác, và không có vi phôi nào của $\mathbb{R}^7$ biến loại này thành loại kia.
:::

::: solution exr:exot-mapping-class
1. Theo phần 1 của @prop:exot-twisted, $\Sigma_\varphi$ đồng phôi với $S^7$, nên nó là một mặt cầu đồng luân có định hướng. Cho $\varphi_0$ và $\varphi_1$ đẳng luân với nhau. Theo phần 1 của @prop:tubn-isotopic-gluing, có một vi phôi từ $\Sigma_{\varphi_0}$ đến $\Sigma_{\varphi_1}$ là ánh xạ đồng nhất trên đĩa thứ nhất. Vậy nó bảo toàn định hướng.
2. Cho $r$ là một phép phản xạ của $D^7$. Gọi $f$ là hợp thành của $r$ rồi đến phép bao hàm của đĩa thứ hai vào $\Sigma_\varphi$. Đĩa thứ hai có định hướng của $-D^7$, nên $f$ bảo toàn định hướng. Gọi $g$ là hợp thành của $r$ rồi đến phép bao hàm của đĩa thứ nhất vào $\Sigma_\psi$. Nó đảo ngược định hướng. Ta tính $\Sigma_\varphi \# \Sigma_\psi$ bằng $f$ và $g$. Phần còn lại là đĩa thứ nhất của $\Sigma_\varphi$ và đĩa thứ hai của $\Sigma_\psi$. Một điểm biên $x$ của đĩa thứ nhất là điểm $\varphi(x)$ của đĩa thứ hai của $\Sigma_\varphi$, tức là điểm $f(r\varphi(x))$. Ánh xạ dán $g \circ f^{-1}$ biến nó thành $g(r\varphi(x))$, là điểm $\varphi(x)$ của đĩa thứ nhất của $\Sigma_\psi$. Đây là điểm $\psi(\varphi(x))$ của đĩa thứ hai. Vậy kết quả là $D^7 \cup_{\psi\varphi} (-D^7) = \Sigma_{\psi\varphi}$. Vì $\Theta_7$ giao hoán, $[\Sigma_{\psi\varphi}] = [\Sigma_\varphi] + [\Sigma_\psi]$ chứng tỏ rằng ánh xạ này là một đồng cấu.
3. Nó là toàn ánh theo phần 3 của @prop:exot-twisted. Theo phần 2 của mệnh đề này và phần 3 của @thm:exot-group, hạt nhân gồm các lớp của mọi $\varphi$ mở rộng được thành một vi phôi của $D^7$. Vậy $\Theta_7$ là nhóm mọi vi phôi của $S^6$ bảo toàn định hướng, modulo các vi phôi mở rộng được lên $D^7$.
:::

::: solution exr:exot-brieskorn
Đây là một định lý của Brieskorn [@brieskorn1966]. Ta chứng minh bước đầu tiên, trích dẫn hai sự kiện, và thực hiện phép đếm.

*Link là một đa tạp.* Cho $f = \sum z_i^{a_i}$. Gradient của $f$ có các thành phần $a_iz_i^{a_i - 1}$, nên $0$ là một giá trị chính quy của $f$ ở ngoài gốc tọa độ. Gọi $m$ là bội chung nhỏ nhất của các $a_i$. Với $t > 0$, ánh xạ $z_i \mapsto t^{m/a_i}z_i$ nhân $f$ với $t^m$. Vậy nó ánh xạ tập $f = 0$ đến chính nó. Chuẩn tăng theo $t$, và đạo hàm của chuẩn không phải là $0$. Vậy mặt cầu $|z| = 1$ gặp $f = 0$ một cách hoành, và link là một đa tạp đóng có số chiều $7$.

*Hai sự kiện.* Với $\delta \neq 0$ nhỏ, tập $F = \{ f = \delta, |z| \leq 1 \}$ là một 8-đa tạp compact khả song và 3-liên thông, và biên của nó vi phôi với link. Brieskorn chứng tỏ rằng với các số mũ này, link là một mặt cầu đồng luân. Ông cũng tính ký số: sai khác một dấu chung, $\sigma(F) = n_+ - n_-$. Ở đây $n_+$ là số các $(i_1, \dots, i_5)$ với $0 < i_l < a_l$ mà tổng $s = \sum i_l/a_l$ nằm giữa $0$ và $1$ modulo $2$, còn $n_-$ là số các bộ có $s$ nằm giữa $1$ và $2$ modulo $2$.

*Phép đếm.* Cho $a = (6r - 1, 3, 2, 2, 2)$. Khi đó $s = \frac32 + \frac{i}{3} + x$ với $i \in \{1, 2\}$ và $x = \frac{l}{6r - 1}$, $0 < l < 6r - 1$. Với $i = 1$, số $s$ nằm giữa $0$ và $1$ modulo $2$ khi và chỉ khi $x > \frac16$. Điều này có nghĩa là $l \geq r$, và có $5r - 1$ số $l$ như thế. Với $i = 2$, điều kiện là $x < \frac56$, và nhờ $x \mapsto 1 - x$, ta lại được $5r - 1$. Vậy $n_+ = 10r - 2$. Có tất cả $2(6r - 2)$ số hạng, và $n_- = 2r - 2$. Do đó $\sigma(F) = \pm 8r$.

*Lớp của link.* Đa tạp $F$ khả song, nên $p_1 = 0$. Theo @eq:exot-eells-kuiper, $28\mu = \mp 4 \cdot 8r/32 = \mp r$. Với $r = 1, \dots, 28$, đó là tất cả các số modulo $28$. Theo @thm:exot-eells-kuiper, các link đại diện cho mọi phần tử của $\Theta_7$. Với $r = 28$, ta được mặt cầu chuẩn tắc.
:::

::: solution exr:exot-gromoll-meyer
Đây là một định lý của Gromoll và Meyer [@gromollmeyer1974]. Ta chứng tỏ rằng thương là một đa tạp và mô tả phần còn lại.

*Tác động này tự do.* Cho $A = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$. Khi đó $q \cdot A = \begin{pmatrix} qa\bar{q} & qb \\ qc\bar{q} & qd \end{pmatrix}$. Các cột của $A$ có độ dài $1$, nên $b$ và $d$ không cùng là $0$. Nếu $q \cdot A = A$ thì $qb = b$ và $qd = d$, nên $q = 1$. Nhóm $S^3$ là compact. Vậy thương $\Sigma$ là một đa tạp trơn có số chiều $\dim Sp(2) - 3 = 10 - 3 = 7$.

*Độ cong.* Nhóm $Sp(2)$ là một nhóm compact có một mêtric song bất biến. Độ cong thiết diện của nó là $\frac14|[X, Y]|^2 \geq 0$ với $X$ và $Y$ trực chuẩn. Nhóm $S^3$ tác động bằng các phép đẳng cự. Vậy thương có một mêtric mà đối với nó, phép chiếu bảo toàn độ dài của các vectơ vuông góc với các quỹ đạo. Theo một công thức của O'Neill, độ cong của thương ít nhất là độ cong của mặt phẳng tương ứng ở phía trên. Vậy nó không âm ở mọi nơi.

*Đó là đa tạp nào?* Trong bài báo, $\Sigma$ được đồng nhất với một trong các phân thớ của Milnor trên $S^4$ có số $\ell$ khác $0$. Khi đó @thm:exot-seven-spheres cho thấy nó là một mặt cầu lạ. Ta không chứng minh phần này.
:::

::: solution exr:exot-boundary-orders
Ta gọi `BoundaryOrders(25)`, vì $4 \cdot 25 - 1 = 99$. Danh sách có $24$ phần tử. Chín phần tử đầu tiên có trong bảng của @sec:exot-computing. Một số phần tử khác là:

| $k$ | số chiều | cấp của $bP_{4k}$ | số chữ số |
| --- | ------- | ------------------------------------ | ----- |
| 11 | 43 | 341653284209033216 | 18 |
| 12 | 47 | 8316321134799694594048 | 22 |
| 13 | 51 | 740764429532373450752 | 21 |
| 24 | 95 | 55552840215877228416487781563639526990270253279022678016 | 56 |
| 25 | 99 | 6275595633711632555934157060425864943527467403792351232 | 55 |

Vậy cấp trong số chiều $99$ có $55$ chữ số. Các cấp không tăng theo $k$: cấp trong số chiều $95$ lớn hơn.

*Một số nguyên tố.* Hãy viết cấp thành $2^{2k-2} \cdot (2^{2k-1} - 1) \cdot c$, trong đó $c$ là tử số. Thừa số $2^{2k-1} - 1$ lẻ và lớn hơn $1$. Vậy cấp là một lũy thừa của $2$ nhân với một số nguyên tố khi và chỉ khi $2^{2k-1} - 1$ là số nguyên tố và $c$ là một lũy thừa của $2$. Với $2k - 1 \leq 49$, số $2^{2k-1} - 1$ là số nguyên tố đúng khi $2k - 1 = 3, 5, 7, 13, 17, 19, 31$, tức là khi $k = 2, 3, 4, 7, 9, 10, 16$. Các tử số ứng với những $k$ này là
$$ 1, \ 2, \ 1, \ 2, \ 87734, \ 174611, \ 7709321041217 . $$
Ba số cuối cùng không phải là lũy thừa của $2$. Vậy câu trả lời là $k = 2, 3, 4, 7$, và các cấp là $4 \cdot 7$, $32 \cdot 31$, $64 \cdot 127$ và $8192 \cdot 8191$. Chương trình tìm được cùng danh sách đó khi nó chia mỗi cấp cho lũy thừa của $2$ trong cấp đó và thử phần còn lại bằng `ProbablyPrime`. Với một số không phải là số nguyên tố, phép thử này chỉ có thể sai với một xác suất nhỏ.
:::

::: solution exr:exot-lean-values
Số $(k^2 - 1) \bmod 7$ chỉ phụ thuộc vào $k \bmod 7$. Vậy tập vô hạn trở thành danh sách gồm bảy số dư. Tactic `omega` chứng minh rằng một trong các số dư này xuất hiện, và `simp` tính từng trường hợp.

```lean
import Mathlib.LinearAlgebra.Matrix.Cartan.Basic
import Mathlib.Algebra.Ring.Parity
import Mathlib.Tactic

theorem milnor_values (k : ℤ) (_hk : Odd k) :
    (k ^ 2 - 1) % 7 = 0 ∨ (k ^ 2 - 1) % 7 = 1 ∨
      (k ^ 2 - 1) % 7 = 3 ∨ (k ^ 2 - 1) % 7 = 6 := by
  have h : k % 7 = 0 ∨ k % 7 = 1 ∨ k % 7 = 2 ∨ k % 7 = 3 ∨
      k % 7 = 4 ∨ k % 7 = 5 ∨ k % 7 = 6 := by omega
  rcases h with h | h | h | h | h | h | h <;>
    simp [pow_two, Int.sub_emod, Int.mul_emod, h]

theorem all_values : ∀ r ∈ ({0, 1, 3, 6} : Finset ℤ),
    ∃ k : ℤ, Odd k ∧ (k ^ 2 - 1) % 7 = r := by
  intro r hr
  simp only [Finset.mem_insert, Finset.mem_singleton] at hr
  rcases hr with rfl | rfl | rfl | rfl
  · exact ⟨1, ⟨0, by norm_num⟩, by norm_num⟩
  · exact ⟨3, ⟨1, by norm_num⟩, by norm_num⟩
  · exact ⟨5, ⟨2, by norm_num⟩, by norm_num⟩
  · exact ⟨7, ⟨3, by norm_num⟩, by norm_num⟩

theorem plumbing_does_not_close (p₂ : ℤ) : 45 * 8 ≠ 7 * p₂ := by
  omega

#check @CartanMatrix.E₈_det
```

Giả thiết rằng $k$ lẻ không được dùng đến, nên tên của nó bắt đầu bằng dấu `_`. Đây không phải là ngẫu nhiên: $k$ và $k + 7$ có cùng số dư modulo $7$, và một trong hai số là số lẻ. Định lý thứ hai cho thấy cả bốn giá trị đều xuất hiện, với $k = 1, 3, 5, 7$. Định lý thứ ba nói rằng $p_2 = 45 \cdot 8/7$ không phải là một số nguyên. Đây là bước cuối cùng cho phép dán ống.

Định thức của ma trận của phép dán ống cũng có trong Mathlib. Dòng `#check @CartanMatrix.E₈_det` in ra một định lý: định thức của ma trận Cartan của $E_8$ là $1$. Ma trận đó có $-1$ cho mỗi cạnh thay cho số $1$ của ta. Hãy tô các đỉnh của cây bằng hai màu sao cho mỗi cạnh có cả hai màu. Hãy đổi dấu mọi hàng và mọi cột của một màu. Khi đó mỗi phần tử ứng với một cạnh đổi dấu đúng một lần, đường chéo không đổi, và định thức vẫn như cũ.
:::
