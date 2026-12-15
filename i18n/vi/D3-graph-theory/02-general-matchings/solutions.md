---
title: Lời giải
source: content/D3-graph-theory/02-general-matchings/solutions.md
source_hash: "1da468d2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gmat-odd-components
1. Với $K_{1,3}$, $\nu = 1$, và $S$ là tâm cho $3 - 1 = 2$, nên $\operatorname{def} = 2$. Với $P_5$, $\nu = 2$ và $\operatorname{def} = 1$, từ $S = \emptyset$.
2. Phép đổi bỏ $ab$ và $cd$ và thêm $rd$, $cb$ và $af$. Cặp ghép mới $\{rd, bc, af\}$ phủ cả sáu đỉnh.
3. $n - \lvert S \rvert$ đỉnh của $G - S$ chia vào các thành phần liên thông. Các thành phần chẵn có tổng chẵn, nên $\operatorname{odd}(G - S) \equiv n - \lvert S \rvert \equiv \lvert S \rvert \pmod 2$.
:::

::: answer chk:gmat-tutte
1. Hai thành phần lẻ trở thành một thành phần có số đỉnh chẵn. Các thành phần khác không thay đổi.
2. Đỉnh $d$ không phải là $a$ hay $c$, vì cả hai đỉnh này đều kề với $b$. Vậy cạnh của $M_1$ tại $d$ không phải là $ac$, và nó là một cạnh của $G^*$ khác $ac$.
3. Lấy hai bản sao của $K_4$ bị bỏ đi một cạnh $uv$. Trong mỗi bản sao, thêm một đỉnh $z$ kề với $u$ và $v$, và nối hai đỉnh $z$ bằng một cạnh, đó là cầu. Một cặp ghép hoàn hảo lấy cầu và, trong mỗi bản sao, hai cạnh nối $u$ và $v$ với hai đỉnh còn lại.
:::

::: answer chk:gmat-tutte-berge
1. Giá trị là $\nu = 1$. Tâm $S$ cho $\operatorname{def}_G(S) = k - 1 = (k + 1) - 2$, nên nó là một rào chắn.
2. Cặp ghép $\{s_1 u_3, s_2 u_2, s_3 a, bc, de, gh\}$ có 6 cạnh và bỏ sót $u_1$.
3. Đây là phần thứ hai của @cor:gmat-barrier-maximum: mỗi đỉnh của $S$ được ghép vào một thành phần lẻ.
:::

::: answer chk:gmat-factor-critical
1. Với $C_5$: $P_0 = v_1$ và tai đóng $P_1 = C_5$. Với $K_5$: $P_0 = 1$, tai đóng $1\,2\,3\,1$, tai đóng $1\,4\,5\,1$, và sáu cạnh còn lại làm các tai độ dài 1.
2. Đồ thị $G - w$ có cặp ghép hoàn hảo $\{xp, qy, st\}$, và $G - t$ có $\{ws, xp, qy\}$.
3. Cho $v$ có đỉnh kề duy nhất là $u$, và cho $w$ là một đỉnh thứ ba. Trong $G - u$, đỉnh $v$ cô lập, nên $G - u$ không có cặp ghép hoàn hảo.
:::

::: answer chk:gmat-gallai-edmonds
1. Với $K_{1,3}$: $D$ là tập các lá, $A$ là tâm, và $C = \emptyset$. Với $P_4$: $D = A = \emptyset$ và $C$ là toàn bộ $P_4$, vì $P_4$ có cặp ghép hoàn hảo.
2. Ở đây $n = 9$, $c(D) = 2$ và $\lvert A \rvert = 1$, nên $\nu = (9 - 2 + 1)/2 = 4$.
3. Cặp ghép $\{a_1 d_4, a_2 d_5, d_1 d_3, c_1 c_2, c_3 c_4\}$ có 5 cạnh và bỏ sót $d_2$.
:::

::: answer chk:gmat-blossom
1. Chu trình là $r\,a_1\,b_1\,b_3\,a_3\,b_2\,a_2\,r$, và các đỉnh lẻ của nó là $a_1$, $a_2$ và $a_3$. Chúng trở thành chẵn sau phép co.
2. Một bông hoa là một chu trình lẻ của đồ thị đã co. Theo quy nạp, mỗi đỉnh của nó đại diện cho một số lẻ đỉnh của $G$, và tổng của một số lẻ các số lẻ là số lẻ.
3. Đường đi vào $B$ tại $c_4$. Phía có độ dài chẵn từ $b$ tới $c_4$ là $b\,c_1\,c_2\,c_3\,c_4$, nên đường đi được nâng là $r\,u\,b\,c_1\,c_2\,c_3\,c_4\,h\,g\,f$.
:::

::: answer chk:gmat-gallai-identities
1. Với $P_5$: $\alpha = 3$, $\beta = 2$, $\nu = 2$ và $\beta' = 3$. Cả hai tổng đều bằng 5.
2. Một cạnh bất kỳ của một tam giác có hai đầu mút được hai cạnh kia phủ, nên có thể bỏ nó đi.
3. Mỗi lá cần một cạnh riêng, nên $\beta' = k$. Ngoài ra $\nu = 1$, và $1 + k = n$.
:::

## Bài tập

::: solution exr:gmat-tutte-small
1. $\nu = 1$, và tâm là một rào chắn với $\operatorname{def} = 4 - 1 = 3$.
2. $\nu = 3$, và $\emptyset$ là một rào chắn với $\operatorname{def} = 1$.
3. $\nu = 3$: cạnh nối và một cạnh trong mỗi tam giác. Đồ thị có cặp ghép hoàn hảo, nên $\operatorname{def} = 0$ và $\emptyset$ là một rào chắn.
4. $\nu = 5$, và $\{s, t\}$ là một rào chắn: $G - \{s, t\}$ có bốn thành phần lẻ $abc$, $def$, $hij$ và $g$, nên $\operatorname{def} = 4 - 2 = 2$.
5. $\nu = 2$, và phía có hai đỉnh là một rào chắn với $\operatorname{def} = 5 - 2 = 3$.

`Max` trả về các cỡ, và `Odd` của mỗi rào chắn cho $\nu = (n - \operatorname{odd} + \lvert S \rvert)/2$. `GallaiEdmonds` trả về rào chắn $A$ trong mỗi trường hợp.
:::

::: solution exr:gmat-find-barrier
Mọi cạnh của $T$ có đầu mút $b$ hoặc $d$, nên một cặp ghép có nhiều nhất hai cạnh, và $\{ab, de\}$ có hai cạnh. Vậy $\nu(T) = 2$. Tập $\{b, d\}$ để lại năm đỉnh đơn lẻ $a$, $f$, $c$, $e$ và $g$, nên $\operatorname{def}_T(\{b, d\}) = 3 = 7 - 2 \cdot 2$. Nó là một rào chắn.

Trong @fig:gmat-gallai-edmonds, $n = 11$ và $\nu = 5$, nên $\operatorname{def} = 1$. Đồ thị liên thông và có số đỉnh lẻ, nên $\operatorname{def}(\emptyset) = 1$. Đồ thị bỏ $a_1$ có các thành phần lẻ $d_1 d_2 d_3$ và bảy đỉnh còn lại, nên giá trị là $2 - 1 = 1$. Đồ thị bỏ $a_1$ và $a_2$ có các thành phần lẻ $d_1 d_2 d_3$, $d_4$ và $d_5$ và thành phần chẵn $C$, nên giá trị là $3 - 2 = 1$.
:::

::: solution exr:gmat-ge-path-star
Với $n$ chẵn, $P_n$ có cặp ghép hoàn hảo, nên $C$ là toàn bộ $P_n$. Với $n$ lẻ, đánh số các đỉnh $1, \dots, n$. Đồ thị $P_n - v$ có cặp ghép hoàn hảo đúng khi $v$ lẻ, vì khi đó cả hai phần đều có số đỉnh chẵn. Vậy $D$ là tập các vị trí lẻ, $A$ là tập các vị trí chẵn, và $C = \emptyset$. Với $K_{1,k}$ và $k \ge 2$, mọi cặp ghép cực đại có một cạnh, và nó bỏ sót mọi lá trừ một lá. Tâm luôn được phủ. Vậy $D$ là tập các lá và $A$ là tâm.
:::

::: solution exr:gmat-tree-unique
Cho $M$ và $M'$ là các cặp ghép hoàn hảo của một cây. Mỗi đỉnh có bậc 0 hoặc 2 trong $M \mathbin{\triangle} M'$, nên các cạnh của nó tạo thành các chu trình rời nhau. Một cây không có chu trình, nên $M \mathbin{\triangle} M' = \emptyset$ và $M = M'$.
:::

::: solution exr:gmat-petersen-minus
Đánh số chu trình ngoài là $0, \dots, 4$, các nan hoa là $i \,(i + 5)$, và chu trình trong là $5\,7\,9\,6\,8\,5$. Theo @thm:match-petersen, $P$ có cặp ghép hoàn hảo, nên $\nu(P - v) \ge 4$, và $P - v$ có 9 đỉnh, nên $\nu(P - v) = 4$.

Đồ thị Petersen có đường kính 2. Các tự đẳng cấu của nó đưa mỗi cạnh tới mỗi cạnh khác, và mỗi cặp đỉnh ở khoảng cách 2 tới mỗi cặp như vậy khác. Nếu $u$ và $v$ kề nhau, lấy một cặp ghép hoàn hảo của $P$ và một tự đẳng cấu đưa một cạnh của nó tới $uv$. Ảnh bỏ đi $uv$ là một cặp ghép hoàn hảo của $P - u - v$. Với $u = 0$ và $v = 2$, cặp ghép $\{1\,6, 3\,4, 5\,8, 7\,9\}$ là hoàn hảo trong $P - u - v$.
:::

::: solution exr:gmat-edge-through
Đặt $G' = G - x - y$ và cho $S' \subseteq V(G')$. Đặt $S = S' \cup \{x, y\}$. Như trong chứng minh của @cor:gmat-petersen-again, mỗi thành phần lẻ của $G - S$ gửi ít nhất 3 cạnh tới $S$. Các đỉnh của $S$ có nhiều nhất $3\lvert S \rvert$ đầu mút cạnh, và cạnh $xy$ dùng hai trong số đó bên trong $S$. Vậy $3 \operatorname{odd}(G - S) \le 3\lvert S \rvert - 2$, và $\operatorname{odd}(G - S) \le \lvert S \rvert - 1$. Đồ thị $G$ có số đỉnh chẵn, nên $\operatorname{odd}(G - S)$ và $\lvert S \rvert$ có cùng tính chẵn lẻ, và $\operatorname{odd}(G - S) \le \lvert S \rvert - 2$. Vì $G' - S' = G - S$ nên điều này là $\operatorname{odd}(G' - S') \le \lvert S' \rvert$. Theo @thm:gmat-tutte, $G'$ có cặp ghép hoàn hảo, và cùng với $xy$ nó là một cặp ghép hoàn hảo của $G$.
:::

::: solution exr:gmat-blossom-run
Vòng 1: các gốc là 1, 2 và 3. Đỉnh 1 quét 2, đỉnh này chẵn trong một cây khác. Phép đổi cho $M = \{12, 45, 67, 89\}$.

Vòng 2: gốc là 3, đỉnh tự do duy nhất. Nó quét 2, 4 và 7. Các đỉnh này trở thành lẻ, và 1, 5 và 6 trở thành chẵn. Đỉnh 1 chỉ quét bạn cặp của nó. Đỉnh 5 quét 6, đỉnh này chẵn trong chính cây của nó. Các đường đi lên từ 5 và 6 gặp nhau tại 3, nên bông hoa $3\,4\,5\,6\,7$ với đế 3 được co, và 4 và 7 trở thành chẵn. Đỉnh 6 chỉ quét các đỉnh của bông hoa. Đỉnh 4 quét 8, đỉnh này trở thành lẻ, và 9 trở thành chẵn. Các đỉnh 7 và 9 không thêm gì, và hàng đợi rỗng.

Các đỉnh lẻ cho $A = \{2, 8\}$, và $\nu = 4$. Đồ thị $G - A$ có các thành phần lẻ $\{1\}$, $\{3, 4, 5, 6, 7\}$ và $\{9\}$. Vậy $\operatorname{def}(A) = 3 - 2 = 1 = 9 - 2 \cdot 4$, và @eq:gmat-tutte-berge đúng.
:::

::: solution exr:gmat-cube-gallai
Khối lập phương $Q_3$ là đồ thị hai phía với hai phía có 4 đỉnh, và nó có cặp ghép hoàn hảo. Vậy $\nu = 4$, $\beta = 4$ theo định lý Kőnig, $\alpha = 8 - 4 = 4$ và $\beta' = 8 - 4 = 4$.

Đồ thị Petersen có cặp ghép hoàn hảo, nên $\nu = 5$ và $\beta' = 5$. Một tập độc lập có nhiều nhất 2 đỉnh trên chu trình ngoài độ dài 5 và nhiều nhất 2 đỉnh trên chu trình trong, và $\{0, 2, 8, 9\}$ là độc lập. Vậy $\alpha = 4$ và $\beta = 10 - 4 = 6$.
:::

::: solution exr:gmat-factor-critical-condition
Cho $G$ tới hạn nhân tử, $S$ khác rỗng và $v \in S$. Theo @thm:gmat-tutte áp dụng cho $G - v$, $\operatorname{odd}(G - S) = \operatorname{odd}((G - v) - (S - v)) \le \lvert S \rvert - 1$. Ngược lại, cho điều kiện đúng và cho $v$ là một đỉnh. Với $S' \subseteq V(G - v)$, đặt $S = S' \cup \{v\}$. Khi đó $\operatorname{odd}((G - v) - S') = \operatorname{odd}(G - S) \le \lvert S' \rvert$, nên $G - v$ có cặp ghép hoàn hảo theo @thm:gmat-tutte.
:::

::: solution exr:gmat-tutte-berge-from-tutte
Theo @prop:gmat-deficiency-parity, $d \equiv n \pmod 2$, nên $G'$ có một số chẵn $n + d$ đỉnh. Cho $S' \subseteq V(G')$. Nếu $S'$ bỏ sót một đỉnh mới thì đỉnh đó kề với mọi đỉnh khác, nên $G' - S'$ liên thông hoặc rỗng. Số đỉnh của nó có cùng tính chẵn lẻ với $n + d - \lvert S' \rvert$, tức là với $\lvert S' \rvert$. Nếu số đó lẻ thì $\lvert S' \rvert \ge 1$, và $\operatorname{odd}(G' - S') \le 1 \le \lvert S' \rvert$. Ngược lại $\operatorname{odd}(G' - S') = 0$. Nếu $S'$ chứa mọi đỉnh mới, đặt $S = S' \cap V(G)$. Khi đó $G' - S' = G - S$, và $\operatorname{odd}(G - S) \le \lvert S \rvert + d = \lvert S' \rvert$ theo định nghĩa của $d$.
:::

::: solution exr:gmat-factor-critical-ears
Cho $P$ có các đầu mút $x$ và $y$ trong $H$, với $x = y$ khi là tai đóng, và các đỉnh trong $p_1, \dots, p_{2k}$ theo thứ tự từ $x$. Cho $v$ là một đỉnh của $H \cup P$. Nếu $v \in H$, một cặp ghép hoàn hảo của $H - v$ cùng các cạnh $p_1 p_2, \dots, p_{2k-1} p_{2k}$ là đủ. Nếu $v = p_i$ với $i$ lẻ, lấy $p_1 p_2, \dots, p_{i-2} p_{i-1}$ và $p_{i+1} p_{i+2}, \dots, p_{2k-2} p_{2k-1}$, cạnh $p_{2k} y$, và một cặp ghép hoàn hảo của $H - y$. Nếu $i$ chẵn, lấy $x p_1$, $p_2 p_3, \dots, p_{i-2} p_{i-1}$ và $p_{i+1} p_{i+2}, \dots, p_{2k-1} p_{2k}$, và một cặp ghép hoàn hảo của $H - x$.
:::

::: solution exr:gmat-stability
Mọi cặp ghép cực đại $M$ của $G$ đều phủ $a$, vì $a \notin D(G)$. Bỏ cạnh của nó tại $a$ đi, $M$ là một cặp ghép của $G - a$ có $\nu(G) - 1$ cạnh. Một cặp ghép của $G - a$ có $\nu(G)$ cạnh sẽ là một cặp ghép cực đại của $G$ bỏ sót $a$. Vậy $\nu(G - a) = \nu(G) - 1$. Lập luận này áp dụng cho một $M$ bỏ sót $v \in D(G)$ cho thấy $v \in D(G - a)$.

Bây giờ cho $v \in D(G - a)$, và lấy $M'$, $b$ và $N$ như trong gợi ý. Nếu $b = v$ thì xong. Nếu $M'$ bỏ sót $b$ thì $M' + ab$ là một cặp ghép cực đại của $G$ bỏ sót $v$. Ngược lại, $b$ là đầu mút của một đường đi $Q$ trong $M' \mathbin{\triangle} N$ bắt đầu bằng một cạnh của $M'$. Nếu $Q$ có số cạnh lẻ thì $N \mathbin{\triangle} Q$ sẽ là một cặp ghép lớn hơn $N$. Vậy $Q$ có số cạnh chẵn, và đầu mút kia $z$ của nó bị $M'$ bỏ sót. Nếu $z = a$ thì $N \mathbin{\triangle} Q$ sẽ là một cặp ghép cực đại của $G$ bỏ sót $a$. Vậy $Q$ tránh $a$. Nếu $z \ne v$ thì $(M' \mathbin{\triangle} Q) + ab$ là một cặp ghép cực đại của $G$ bỏ sót $v$. Nếu $z = v$ thì $N \mathbin{\triangle} Q$ là một cặp ghép như vậy. Trong mọi trường hợp $v \in D(G)$.

Vậy $D(G - a) = D(G)$. Một đỉnh của $G - a$ nằm trong $A(G - a)$ đúng khi nó nằm ngoài $D$ và có một đỉnh kề trong $D$, nên $A(G - a) = A(G) - a$, và phần còn lại là $C(G)$.
:::

::: solution exr:gmat-dulmage-mendelsohn
1. Theo @thm:gmat-gallai-edmonds, mỗi thành phần liên thông của $G[D]$ là tới hạn nhân tử. Một đồ thị hai phía tới hạn nhân tử là một đỉnh đơn lẻ, nên $D$ độc lập.
2. Không có cạnh nào bên trong $D$, và không cạnh nào nối $D$ với $C$. Một cạnh bên trong $C$ có một đầu mút trong $C \cap X$. Mọi cạnh khác có một đầu mút trong $A$. Vậy $A \cup (C \cap X)$ là một phủ đỉnh. Đồ thị $G[C]$ có cặp ghép hoàn hảo, và mỗi cạnh có một đầu mút trong $X$, nên $\lvert C \cap X \rvert = \lvert C \rvert / 2$. Vì $c(D) = \lvert D \rvert$ nên phần 3 của @thm:gmat-gallai-edmonds cho $\nu = (\lvert A \rvert + \lvert C \rvert + \lvert A \rvert)/2 = \lvert A \rvert + \lvert C \cap X \rvert$. Vậy $\beta \le \nu$, và $\nu \le \beta$ luôn đúng.
:::

::: solution exr:gmat-nested-blossoms
Quy nạp theo các phép co. Một bông hoa mới là một chu trình lẻ $X_1, \dots, X_{2k+1}$ trong đồ thị đã co, và mỗi $X_j$ là một đỉnh của $G$ hoặc, theo quy nạp, một tập cảm sinh một đồ thị con tới hạn nhân tử. Cho $x \in X_i$. Đi vòng quanh chu trình từ $X_{i+1}$ và ghép $X_{i+1}$ với $X_{i+2}$, $X_{i+3}$ với $X_{i+4}$, và cứ thế. Với mỗi cặp, lấy một cạnh của $G$ cho ra cạnh tương ứng của chu trình. Mỗi $X_j$ với $j \ne i$ gặp đúng một cạnh đã chọn, tại một đỉnh $w_j$. Thêm một cặp ghép hoàn hảo của $X_j - w_j$ với mỗi $j \ne i$ và của $X_i - x$. Kết quả là một cặp ghép hoàn hảo của hợp bỏ đi $x$. Điều này khớp với phần 1 của @thm:gmat-gallai-edmonds, vì các bông hoa cuối cùng là các thành phần liên thông của $G[D]$.
:::

::: solution exr:gmat-tutte-matrix
Viết $\det T = \sum_\sigma \operatorname{sgn}(\sigma) \prod_i T_{i \sigma(i)}$. Một số hạng khác không chỉ khi $i\,\sigma(i)$ là một cạnh với mọi $i$. Cho $\sigma$ cho một số hạng khác không và có một chu trình lẻ. Nó không có điểm bất động, vì $T_{ii} = 0$, nên các chu trình lẻ của nó có độ dài ít nhất 3. Cho $\sigma'$ chạy ngược chu trình lẻ chứa đỉnh nhỏ nhất nằm trên một chu trình lẻ. Khi đó $\sigma'$ có cùng kiểu chu trình và dấu, và $\sigma'' = \sigma$. Tích của nó có cùng các biến, và mỗi phần tử trong số lẻ các phần tử trên chu trình đổi dấu, nên hai số hạng triệt tiêu nhau. Các số hạng còn lại đến từ các $\sigma$ chỉ có chu trình chẵn. Lấy cách một cạnh trên mỗi chu trình chẵn cho một cặp ghép hoàn hảo. Vậy nếu $G$ không có cặp ghép hoàn hảo thì $\det T = 0$.

Ngược lại, cho $M$ là một cặp ghép hoàn hảo, và cho $\sigma_M$ hoán đổi hai đầu mút của mỗi cạnh của $M$. Số hạng của nó là $\pm \prod_{e \in M} x_e^2$. Một hoán vị có đơn thức này dùng mỗi cạnh $ij$ của $M$ hai lần, dưới dạng $\sigma(i) = j$ và $\sigma(j) = i$. Vậy $\sigma_M$ là hoán vị duy nhất như vậy, và đơn thức có hệ số $\pm 1$ trong $\det T$.
:::

::: solution exr:gmat-anderson
Quy nạp theo $n$. Điều kiện Tutte với $S = \emptyset$ làm $n$ chẵn, nên $\operatorname{odd}(G) = 0$, và có một $S$ lớn nhất. Nếu $G$ có một đỉnh thì $S \ne \emptyset$, vì $S = \emptyset$ mà không có thành phần chẵn nào thì không còn đỉnh nào. Theo tính chẵn lẻ của @prop:gmat-deficiency-parity, $\operatorname{odd}(G - S') \equiv \lvert S' \rvert$ với mọi $S'$.

Nếu $G - S$ có một thành phần chẵn $K$, lấy $v \in K$ và $S' = S \cup \{v\}$. Khi đó $K - v$ có số đỉnh lẻ và có một thành phần lẻ, nên $\operatorname{odd}(G - S') \ge \lvert S \rvert + 1 = \lvert S' \rvert$. Cùng với điều kiện Tutte, đây là đẳng thức, và $S$ không phải là lớn nhất.

Cho $K$ là một thành phần lẻ và $v \in K$. Nếu $K - v$ vi phạm điều kiện Tutte với một $T$ nào đó thì $\operatorname{odd}(K - v - T) \ge \lvert T \rvert + 2$ theo tính chẵn lẻ. Với $S' = S \cup \{v\} \cup T$, $\operatorname{odd}(G - S') \ge \lvert S \rvert - 1 + \lvert T \rvert + 2 = \lvert S' \rvert$, nên một lần nữa $S$ không phải là lớn nhất. Vậy $K - v$ thỏa điều kiện Tutte, và theo quy nạp nó có cặp ghép hoàn hảo. Vậy $K$ là tới hạn nhân tử.

Cho $H$ là đồ thị hai phía giữa các thành phần lẻ và $S$, với $K$ kề với $s$ khi $s$ có một đỉnh kề trong $K$. Một tập $\mathcal{K}$ các thành phần có tập đỉnh kề $N \subseteq S$ gồm các thành phần lẻ của $G - N$. Vậy $\lvert \mathcal{K} \rvert \le \operatorname{odd}(G - N) \le \lvert N \rvert$, và định lý Hall ghép mọi thành phần vào $S$. Hai phía có $\lvert S \rvert$ phần tử, nên đây là một cặp ghép hoàn hảo. Ghép mỗi $K$ với đỉnh của nó trong $S$ bằng một cạnh có đầu mút $v_K \in K$, và thêm một cặp ghép hoàn hảo của mỗi $K - v_K$.
:::

::: solution exr:gmat-blocks
Cho $G$ tới hạn nhân tử, cho $B$ là một khối, và cho $v \in B$. Với một đỉnh cắt $c \ne v$ của $G$ nằm trong $B$, cho $G_c$ là $c$ cùng với các đỉnh mà $c$ tách khỏi $B - c$. Cho $M_v$ và $M_c$ là các cặp ghép hoàn hảo của $G - v$ và $G - c$. Các đỉnh của $G_c - c$ không có đỉnh kề nào nằm ngoài $G_c$. Trong $M_c$ chúng được ghép với nhau, nên $\lvert G_c \rvert$ lẻ. Nếu $M_v$ ghép $c$ vào $G_c$ thì $G_c$ sẽ được ghép bên trong chính nó và $\lvert G_c \rvert$ sẽ chẵn. Vậy $M_v$ ghép mỗi đỉnh của $B - v$ với một đỉnh của $B$, và các cạnh của nó trong $B$ tạo thành một cặp ghép hoàn hảo của $B - v$. Một đồ thị tới hạn nhân tử là liên thông, như đã chỉ ra ở @sec:gmat-factor-critical.

Ngược lại, cho $G$ liên thông với các khối tới hạn nhân tử. Thêm các khối vào, mỗi lần một khối, mỗi khối mới $B$ gặp hợp của các khối trước tại một đỉnh cắt $c$. Theo @thm:gmat-factor-critical-ears, $B$ có một phân tích tai lẻ với $P_0 = c$. Các tai của nó là tai hoặc tai đóng của hợp cho tới lúc đó, nên $G$ có một phân tích tai lẻ và là tới hạn nhân tử.
:::
