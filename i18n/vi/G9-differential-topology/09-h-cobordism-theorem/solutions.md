---
title: "Lời giải"
source: content/G9-differential-topology/09-h-cobordism-theorem/solutions.md
source_hash: "23f65350"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hcob-opening
1. Biên trên sau khi gắn dải gồm hai đường tròn, và nắp đóng một trong hai đường tròn đó lại. Đường tròn này chạy qua dải một lần. Vậy $D_2 = (1)$ hoặc $D_2 = (-1)$, tùy theo định hướng của lõi.
2. Không gian $S^2 \times D^4$ bỏ đi một quả cầu nhỏ có, tương đối với biên trong của nó, một phân tích với một quai chỉ số $2$. Phức $C$ là $\mathbb{Z}$ ở bậc $2$ và $0$ ở những bậc khác, nên $H_2(W, V) = \mathbb{Z}$.
3. Có. Dãy khớp cho $\chi(W) = \chi(V)$. Các nhóm có hệ số trong $\mathbb{Z}/2$ cũng bằng $0$, và theo @thm:hndl-duality, $H_*(W, V'; \mathbb{Z}/2)$ cũng vậy. Do đó $\chi(W) = \chi(V')$.
:::

::: answer chk:hcob-statement
1. Đa tạp $W$ là compact, vì $V$ đóng. Nó đơn liên, vì nó có kiểu đồng luân của $V$, và cả hai đầu đều là các bản sao của $V$. Tập $V \times 0$ là một co rút biến dạng, nên $H_*(W, V) = 0$. Số chiều phải ít nhất là $6$, nên $\dim V \geq 5$.
2. Có. Nó vi phôi với $S^{n-1} \times [\frac12, 1]$ qua $x \mapsto (x/|x|, |x|)$, nếu quả cầu có tâm $\mathbf{0}$ và bán kính $\frac12$. Vậy nó là một h-cobordism từ $S^{n-1}$ đến $S^{n-1}$.
3. Hàng “liên thông”. Nếu $W$ là một h-cobordism và $V$ có hai thành phần thì $W$ cũng có hai thành phần, và $V'$ có một thành phần trong mỗi thành phần đó. Vậy hãy áp dụng định lý cho từng thành phần.
:::

::: answer chk:hcob-first
1. 0-quai là cái đĩa, và mặt cầu đai của nó là toàn bộ đường tròn biên của đĩa. Dải nối đường tròn này với miền ở bên trái. Vậy mặt cầu dán của 1-quai gồm hai điểm, và một trong hai điểm là điểm của đường tròn mà tại đó dải kết thúc.
2. Mặt cầu đai của 0-quai là toàn bộ mặt cầu $\partial D^n$. Mặt cầu dán có hai điểm. Nếu một điểm nằm trên $V$ và một điểm nằm trên $\partial D^n$ thì giao là đúng một điểm, và các điểm hoành với một phần mở của mức.
3. Để có đồ thị. Vì $S$ hoành với $B = \{ x = 0 \}$, phép chiếu của $S$ xuống $x$ là một vi phôi địa phương tại điểm chung. Vậy ở gần $B$, mặt cầu $S$ là đồ thị của một hàm theo $x$.
4. Định lý cần $h_\beta$ được gắn vào $Y \cup h_\alpha$. Vì mọi quai có cùng một chỉ số được gắn cùng một lúc với các ảnh rời nhau, ta có thể lấy bất kỳ thứ tự nào. Các quai khác đến sau và được vi phôi mang theo.
:::

::: answer chk:hcob-whitney
1. Số chiều $5$ được dùng khi đĩa trở thành một phép nhúng (@prop:trnv-discs). Đối chiều $3$ của $M$ là $s \geq 3$. Nó được dùng khi đĩa được di chuyển ra khỏi $M$, vì ở vị trí tổng quát một đĩa có số chiều $2$ không gặp một đa tạp con có đối chiều ít nhất là $3$.
2. Hạng của $\xi$ là $r - 1 = 1$ và hạng của $\zeta$ là $s - 1 = 2$. Vậy một vectơ $\mathbf{v}_1$ trong một phân thớ hạng $3$ phải được mở rộng từ biên lên đĩa.
3. Đường cong thuộc về các điểm có $x \neq 0$. Trong các tọa độ này, tờ $N$ chỉ có các điểm có $x = 0$.
4. Khung $\mathbf{v}$ trở lại $q$ dọc theo cả hai phía của hình thấu kính. Hai phiên bản chỉ khớp với nhau nếu chúng có cùng định hướng, và @eq:hcob-sign-frame nói rằng điều này có nghĩa là các dấu ngược nhau. Không có khung này thì không có các tọa độ trong đó cả hai tờ đều thẳng.
:::

::: answer chk:hcob-second
1. Ta cần $2 \leq \lambda$ và $\lambda + 1 \leq 3$. Vậy chỉ có $\lambda = 2$.
2. Khi $\lambda = n - 2$, mặt cầu dán có đối chiều $2$ trong $N$, và phần bù của nó không nhất thiết đơn liên. Với $n = 4$ và $\lambda = 2$, hãy gắn một 2-quai vào $D^4$ dọc theo một đường tròn tầm thường trong $S^3$ với khung pháp $0$. Biên mới là $S^2 \times S^1$, và nhóm của nó là $\mathbb{Z}$.
3. Với $n = 4$, các mức có số chiều $3$. Trong số chiều này, các đường tròn đồng luân với nhau không nhất thiết đẳng luân với nhau, vì có các nút, nên @lem:hcob-circles không còn đúng. Trong Bước 2, các quai đối ngẫu có chỉ số $2$ và $3$, và một ô có số chiều $2$ có thể làm thay đổi nhóm cơ bản. Vậy $N_2$ không nhất thiết đơn liên.
4. Số $c_1$ giảm đi một và $c_3$ tăng thêm một. Dấu của cả hai là $-1$, nên tổng đan dấu không thay đổi.
:::

::: answer chk:hcob-matrix
1. Ma trận này là $I - 3E_{21}$. Quai thứ nhất trượt ba lần qua quai thứ hai, mỗi lần với dấu $-1$.
2. Các cột của nó là một cơ sở của nhóm abel tự do $C_{\lambda+1}$. Vậy mỗi vectơ của cơ sở chính tắc là một tổ hợp nguyên của chúng. Các hệ số tạo thành một ma trận nghịch đảo nguyên.
3. Lượt tiếp theo không dùng dạng cũ. Nó lại bắt đầu từ việc phức mới khớp, chọn các phần tử mới $b_\alpha$ và lại trượt. Chỉ có số các $\lambda$-quai là đáng kể, và số này giảm sau mỗi lượt.
4. Trong Bước 3. Ở đó phân tích được đọc từ $V'$, và @thm:hcob-second-cancellation cần đầu dưới đơn liên.
:::

::: answer chk:hcob-spheres
1. Nhóm $H_3(W, V) \cong H_3(M, B) = \mathbb{Z}^2$ khác $0$. Vậy @thm:hcob-h-cobordism không áp dụng được. Hai đầu đơn liên không gây khó khăn gì.
2. Một ánh xạ tuyến tính giữ nguyên mặt cầu đơn vị là ánh xạ trực giao. Với một ánh xạ như thế, công thức $\rho u \mapsto \rho \varphi^{-1}(u)$ là một ánh xạ tuyến tính của đĩa, nên nó là một vi phôi.
3. h-cobordism $W$ có số chiều $\dim V + 1$, và định lý cần số này ít nhất là $6$.
4. Định lý van Kampen dùng các mảnh $S^2 \times D^k$ và $S^2 \times S^{k-1}$. Khi $k \geq 3$, mặt cầu $S^{k-1}$ đơn liên, nên cả hai mảnh đều đơn liên. Khi $k = 2$, mảnh $P^\circ \times S^1$ có thêm nhóm $\mathbb{Z}$, và việc dán làm mất nhóm này. Vậy kết quả vẫn như cũ, nhưng lập luận dài hơn.
:::

::: answer chk:hcob-limits
1. Tất cả các h-cobordism này có độ xoắn $0$, nên theo @thm:hcob-s-cobordism, mỗi h-cobordism đó là một hình trụ $V \times [0, 1]$. Nói riêng, mỗi đa tạp h-cobordant với $V$ đều vi phôi với $V$.
2. Theo @lem:hcob-elementary, mỗi ma trận nguyên có định thức $\pm 1$ là tích của các ma trận sơ cấp và của một ma trận đường chéo có các phần tử $\pm 1$. Ma trận đường chéo này là một ma trận $(\pm 1)$ cỡ $1$ được làm cho lớn hơn, và được liên hợp bằng một ma trận đổi chỗ hai tọa độ. Nhóm này giao hoán, nên lớp của nó cũng bằng $0$.
3. Hãy dán một đĩa $D^4$ vào mỗi đầu của $W$. Kết quả $\Sigma$ đơn liên và có đồng điều của $S^4$. Theo giả thiết, nó vi phôi với $S^4$. Theo @thm:tubn-disc, ta có thể di chuyển một đĩa đến một nửa mặt cầu, rồi di chuyển đĩa kia đến một đĩa tròn nhỏ trong nửa mặt cầu đối diện. Vậy phần bù của hai đĩa là $S^3 \times [0, 1]$. Một vi phôi của đầu $V$ mở rộng được lên hình trụ như một tích, nên ta có thể làm cho nó là ánh xạ đồng nhất trên $V$.
:::

::: answer chk:hcob-computing
1. Trừ cột $2$ hai lần vào cột $1$: $\begin{pmatrix} 1 & 2 \\ 1 & 3 \end{pmatrix}$. Trừ cột $1$ hai lần vào cột $2$: $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$. Trừ cột $2$ vào cột $1$. Đó là ba dòng và năm phép trượt.
2. Một phép trượt không làm thay đổi định thức, và một lần đổi định hướng làm đổi dấu định thức. Vậy đường chéo có tích $2$, và không thể đạt đến ma trận đơn vị. Đối hạt nhân có hai phần tử.
3. Không. Việc qua được phép kiểm tra chỉ chứng minh rằng có một danh sách các phép trượt cho ma trận. Chuyển động của các quai còn cần một cung cho mỗi phép trượt, và một đĩa Whitney cho mỗi cặp điểm phải mất đi. Ma trận không biết những thứ này.
:::

::: answer chk:hcob-g28-link
1. Một phẫu thuật trên một mặt cầu có số chiều $\lambda - 1$ trong một đa tạp có số chiều $m = n - 1$ là điều mà một $\lambda$-quai làm với biên. Cobordism này là vết của phẫu thuật. Với bước cuối cùng, ta cần rằng sau một số phẫu thuật nữa ở phần trong của nó, vết này thỏa mãn $H_*(W, V) = 0$. Khi đó @thm:hcob-h-cobordism biến đồng điều thành một vi phôi.
:::

## Bài tập

::: solution exr:hcob-count
1. Với một phức gồm các nhóm abel tự do có hạng hữu hạn, tổng đan dấu của các hạng bằng tổng đan dấu của các hạng của đồng điều. Phức $C$ có các hạng $c_\lambda$ và có đồng điều $H_*(W, V) = 0$. Vậy tổng này bằng $0$.
2. Phức $0 \to C_4 \to C_3 \to C_2 \to 0$ khớp. Vậy $D_3$ là toàn ánh và có hạng $c_2$, còn $D_4$ là đơn ánh và có hạng $c_4$. Ngoài ra $c_3 = c_2 + c_4$.
3. Phức $0 \to C_4 \to C_3 \to 0$ khớp, nên $D_4$ là một đẳng cấu. Do đó $c_3 = c_4$ và $\det D_4 = \pm 1$.
:::

::: solution exr:hcob-one-five
1. Quai $h_2$ trượt năm lần qua $h_1$ với dấu $-1$. Mỗi phép trượt trừ cột $1$ vào cột $2$, nên phần tử $5$ giảm xuống $0$.
2. Ta có $P = \begin{pmatrix} 1 & -5 \\ 0 & 1 \end{pmatrix}$ và $P^{-1} = \begin{pmatrix} 1 & 5 \\ 0 & 1 \end{pmatrix}$. Ma trận thứ hai chính là $D_{\lambda+1}$, và điều này phải đúng khi $D_{\lambda+1} P = I$.
3. Gọi $\mathbf{x}$ là cột này. Vì $D_{\lambda+1} D_{\lambda+2} = 0$, ta có $D_{\lambda+1}\mathbf{x} = \mathbf{0}$. Ma trận $D_{\lambda+1}$ khả nghịch, nên $\mathbf{x} = \mathbf{0}$.
:::

::: solution exr:hcob-dimensions
1. Với $r = 1$, $s = 5$, định lý không nói gì. Với $r = 2$, $s = 4$, ta cần điều kiện 2: phần bù của mặt cầu có số chiều $4$ đơn liên. Với $r = s = 3$, điều kiện 1 là đủ: đa tạp bao quanh đơn liên, nên mỗi vòng $C \cup C'$ co rút được.
2. Mức này có số chiều $5$. Các mặt cầu dán của các 3-quai có số chiều $2$, và các mặt cầu đai của các 2-quai có số chiều $6 - 2 - 1 = 3$.
3. Mức này lại có số chiều $5$. Bây giờ các mặt cầu dán của các 4-quai có số chiều $3$, và các mặt cầu đai của các 3-quai có số chiều $2$. Vậy $s = 2$, nhưng định lý cần $s \geq 3$. Ta có thể đổi tên của hai mặt cầu cho nhau. Khi đó $r = 2$ và $s = 3$, và điều kiện 2 hỏi phần bù của mặt cầu dán có đơn liên hay không. Đây là điều mà ta thấy khi nhìn từ $V'$.
:::

::: solution exr:hcob-cylinder-pair
*Các chỉ số $0$ và $1$.* Bắt đầu với một vành cổ của $V$ và một đĩa tách rời, là 0-quai. Một dải nối mép ngoài của vành cổ với đĩa. Mặt cầu đai là đường tròn biên của đĩa. Mặt cầu dán gồm hai đầu của lõi của dải, một đầu trên vành cổ và một đầu trên đĩa. Điểm chung là đầu nằm trên đĩa, và $D_1 = (1)$ hoặc $(-1)$.

*Các chỉ số $1$ và $2$.* Gắn một dải có cả hai chân vào mép ngoài của vành cổ, không xoắn. Biên trên bây giờ có hai đường tròn, một đường tròn nhỏ ở phía trong và một đường tròn lớn ở phía ngoài. Mặt cầu đai gồm hai trung điểm của hai cạnh dài của dải. Một nắp trên đường tròn nhỏ cho hình vành khăn. Mặt cầu dán là đường tròn nhỏ, và nó chứa đúng một trong hai điểm. Vậy $D_2 = (1)$ hoặc $(-1)$.
:::

::: solution exr:hcob-three-slides
1. Cho $h_1$ trượt qua $h_2$ với dấu $+$, rồi $h_2$ trượt qua $h_1$ với dấu $-$, rồi $h_1$ trượt qua $h_2$ với dấu $+$:
$$ \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} \to \begin{pmatrix} 1 & 1 \\ -1 & 0 \end{pmatrix} \to \begin{pmatrix} 1 & 0 \\ -1 & 1 \end{pmatrix} \to \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} . $$
2. Một phép trượt nhân ma trận với $I + mE_{ji}$, và định thức của ma trận này là $1$. Vậy các phép trượt giữ nguyên định thức, và ở đây định thức là $-1$. Một lần đổi định hướng của lõi của $h_1$ cho ma trận của phần 1. Sau đó là ba phép trượt trên.
3. Cơ sở đi từ $(e_1, e_2)$ đến $(e_1 + e_2, e_2)$, rồi đến $(e_1 + e_2, -e_1)$, rồi đến $(e_2, -e_1)$. Vậy ba phép trượt đổi chỗ hai quai và đảo chiều một trong hai quai đó.
:::

::: solution exr:hcob-other-side
1. Theo @thm:coh-uct, mọi nhóm $H^j(W, V)$ bằng $0$, vì mọi $H_i(W, V)$ bằng $0$. Đối ngẫu cho $H_k(W, V') \cong H^{n-k}(W, V) = 0$, với vai trò của $V$ và $V'$ đổi cho nhau.
2. Gọi $C$ là phức của một phân tích tương đối với $V$. Nó khớp và gồm các nhóm abel tự do có hạng hữu hạn. Vậy mỗi $C_\lambda$ là $\ker D_\lambda \oplus C_\lambda'$, và $D_\lambda$ ánh xạ $C_\lambda'$ đẳng cấu lên $\ker D_{\lambda-1}$. Ở đây ta dùng việc $\ker D_{\lambda-1}$ là nhóm tự do. Vậy trong các cơ sở thích hợp, mỗi ma trận là $\begin{pmatrix} 0 & I \\ 0 & 0 \end{pmatrix}$. Các ma trận chuyển vị cũng có dạng này, với các khối theo thứ tự ngược lại, và chúng tạo thành một phức khớp. Theo @eq:hndl-dual-matrix, sai khác các dấu, chúng là các ma trận của phân tích đối ngẫu, và các dấu không làm thay đổi hạt nhân cũng như ảnh.
3. Trong mệnh đề này, $W$ đơn liên, nên nó định hướng được theo phần 4 của @prop:pdual-orientation-cover, áp dụng cho phần trong. Vậy phần 1 cho thấy điều kiện 2 kéo theo điều kiện 3. Hãy lật ngược $W$: cùng lập luận đó với $V$ và $V'$ đổi cho nhau cho chiều kia.
:::

::: solution exr:hcob-contractible
1. Nếu $\partial M = \emptyset$ thì $M$ là một đa tạp đóng liên thông có định hướng và $H_n(M) \cong \mathbb{Z}$ (@thm:pdual-closed). Nhưng $n \geq 2$, và $M$ có đồng điều của một điểm.
2. Theo @thm:hndl-duality với $V = \emptyset$ và $V' = \partial M$, ta có $H_k(M, \partial M) \cong H^{n-k}(M)$. Nhóm này là $\mathbb{Z}$ khi $k = n$ và bằng $0$ với mọi $k$ khác. Dãy khớp của cặp với các nhóm rút gọn cho $\tilde{H}_{k}(\partial M) \cong H_{k+1}(M, \partial M)$ với mọi $k$, vì $\tilde{H}_*(M) = 0$. Vậy $\tilde{H}_{n-1}(\partial M) \cong \mathbb{Z}$, và mọi nhóm rút gọn khác bằng $0$. Đây là đồng điều của $S^{n-1}$.
3. Theo phần 2, $H_0(\partial M) = \mathbb{Z}$ và $H_1(\partial M) = 0$. Vậy $\partial M$ là một mặt đóng có định hướng có giống $0$, tức là một mặt cầu (@thm:cw-classification).
:::

::: solution exr:hcob-minus-disc
Đặt $B = f(D^n)$ và gọi $c$ là tâm của nó. Tập $B \setminus c$ có thể được đẩy dọc theo các tia đến $\partial B$, nên $M$ là một co rút biến dạng của $\Sigma \setminus c$. Một điểm có đối chiều $n \geq 3$. Theo phần 2 của @prop:trnv-complement, $\pi_1(M) \cong \pi_1(\Sigma \setminus c) \cong \pi_1(\Sigma) = 1$, và $M$ liên thông.

Theo phép cắt bỏ, $H_k(M, \partial M) \cong H_k(\Sigma, B)$. Vì $B$ co rút được, nhóm này là $\tilde{H}_k(\Sigma)$. Vậy nó là $\mathbb{Z}$ khi $k = n$ và bằng $0$ với mọi $k$ khác. Đa tạp $M$ có định hướng như một phần của $\Sigma$. Theo đối ngẫu, $H^{j}(M) \cong H_{n-j}(M, \partial M)$, và nhóm này bằng $0$ khi $j \geq 1$. Các nhóm $H_j(M)$ hữu hạn sinh. Theo @thm:coh-uct, $\operatorname{Hom}(H_j(M), \mathbb{Z}) = 0$ và $\operatorname{Ext}(H_{j}(M), \mathbb{Z}) = 0$ với mỗi $j \geq 1$. Đẳng thức thứ nhất nói rằng $H_j(M)$ hữu hạn, và khi đó đẳng thức thứ hai nói rằng nó bằng $0$.
:::

::: solution exr:hcob-linear-gluing
1. Một ánh xạ trực giao của $S^{n-1}$ là hạn chế của một vi phôi tuyến tính của $D^n$. Vậy đây là một trường hợp của phần 2.
2. Cho $\varphi = \Phi|_{S^{n-1}}$ với một vi phôi $\Phi$ của $D^n$. Ta dùng phần 2 của @prop:tubn-isotopic-gluing với ánh xạ dán thứ nhất $\varphi$, ánh xạ dán thứ hai $\varphi' = \mathrm{id}$, $\alpha = \mathrm{id}$ trên đĩa thứ nhất và $\beta = \Phi^{-1}$ trên đĩa thứ hai. Điều kiện là $\varphi' \circ \alpha = \beta \circ \varphi$ trên mặt cầu, và cả hai vế đều là ánh xạ đồng nhất. Vậy $D^n \cup_\varphi D^n \cong D^n \cup_{\mathrm{id}} D^n$. Vế phải là $S^n$ với hai nửa mặt cầu của nó.
3. Cho $\psi_t$ là một phép đẳng luân từ $\mathrm{id}$ đến $\psi$ qua các vi phôi. Khi đó $\varphi \circ \psi_t$ là một phép đẳng luân từ $\varphi$ đến $\varphi\psi$. Theo phần 1 của cùng mệnh đề đó, hai đa tạp vi phôi với nhau.
:::

::: solution exr:hcob-four-handles
*Cobordism.* Lấy hai đĩa đóng rời nhau $B_1$ và $B_2$ trong $M$, và gọi $W$ là phần còn lại sau khi bỏ các phần trong của chúng. Đây là một cobordism từ $V = \partial B_1$ đến $V' = \partial B_2$, cả hai là các mặt cầu $S^5$. Như trong @exr:hcob-minus-disc, $W$ đơn liên. Đặt $M_2 = M \setminus \operatorname{int} B_2$. Nhóm $H_k(M, M_2) \cong H_k(B_2, \partial B_2)$ là $\mathbb{Z}$ khi $k = 6$ và bằng $0$ với mọi $k$ khác, và $H_6(M) \to H_6(M, M_2)$ là một đẳng cấu. Vậy $H_k(M_2) \cong H_k(M)$ khi $k \leq 5$, và $H_6(M_2) = 0$. Theo phép cắt bỏ, $H_k(W, V) \cong H_k(M_2, B_1) = \tilde{H}_k(M_2)$. Nhóm này là $\mathbb{Z}^2$ khi $k = 3$ và bằng $0$ với mọi $k$ khác.

*Chỉ số $2$.* Theo @prop:hcob-index-0-1, $W$ có một phân tích chỉ có các chỉ số $2$, $3$, $4$. Vì $H_2(W, V) = 0$, ánh xạ $D_3$ là toàn ánh. Khi $\lambda = 2 = n - 4$, Bước 2 trong chứng minh của định lý h-cobordism không dùng thêm điều gì khác. Vậy bước này bỏ mọi 2-quai đi, mỗi 2-quai cùng với một 3-quai.

*Chỉ số $4$.* Hãy lật ngược $W$. Các 4-quai bây giờ là các 2-quai. Theo @thm:hndl-duality và @thm:coh-uct, $H_2(W, V') \cong H^4(W, V) \cong \operatorname{Hom}(H_4(W, V), \mathbb{Z}) \oplus \operatorname{Ext}(H_3(W, V), \mathbb{Z}) = 0$, vì $H_3(W, V)$ là nhóm tự do. Vậy cùng bước đó bỏ chúng đi. Không có quai nào với một chỉ số mới xuất hiện.

*Kết thúc.* Chỉ còn lại các 3-quai. Mọi ma trận bằng $0$, nên số các 3-quai là hạng của $H_3(W, V)$, và hạng này là $2$. Bây giờ $B_1$ là một 0-quai, và $B_2$, được gắn ở cuối dọc theo toàn bộ biên của nó, là một 6-quai. Vậy $M$ có bốn quai.
:::

::: solution exr:hcob-slice-exterior
Đặt $D = D^{n+3}$, và gọi $T \cong \Delta \times D^2$ là ống đóng. Phân thớ pháp của $\Delta$ là tầm thường, vì $\Delta$ co rút được.

1. Theo phép cắt bỏ, $H_k(D, X) \cong H_k(T, \Delta \times S^1) \cong H_k(D^2, S^1)$. Nhóm này là $\mathbb{Z}$ khi $k = 2$ và bằng $0$ với mọi $k$ khác. Vì $D$ co rút được, $\tilde{H}_{k-1}(X) \cong H_k(D, X)$. Vậy $H_1(X) = \mathbb{Z}$, và mọi nhóm cao hơn bằng $0$. Phần tử sinh là biên của phần tử sinh của $H_2(D^2, S^1)$: một đường tròn nhỏ $x \times S^1$ quanh $\Delta$.
2. Trong $S = S^{n+2}$, ta được $H_k(S, Y) \cong H_k(K \times D^2, K \times S^1)$. Nhóm này là $\mathbb{Z}$ khi $k = 2$ và khi $k = n + 2$, và bằng $0$ với mọi $k$ khác, vì $K \cong S^n$. (Khi $k = 2$ và $k = n+2$, các lớp là $\text{điểm} \times D^2$ và $K \times D^2$.) Trong dãy của $(S, Y)$, ánh xạ $H_{n+2}(S) \to H_{n+2}(S, Y)$ biến lớp cơ bản thành phần tử sinh $[K \times D^2]$. Vậy nó là một đẳng cấu. Các nhóm $\tilde{H}_k(S)$ khác bằng $0$. Vậy $\tilde{H}_1(Y) \cong H_2(S, Y) = \mathbb{Z}$, và mọi nhóm rút gọn khác bằng $0$. Phần tử sinh là một đường tròn nhỏ quanh $K$, và trong $X$ nó cũng là một đường tròn nhỏ quanh $\Delta$. Vậy $H_*(Y) \to H_*(X)$ là một đẳng cấu, và $H_*(X, Y) = 0$.
:::

::: solution exr:hcob-surface-curves
*Đường tròn.* Lấy một đường tròn $a_1$ trong $F_1$ không chia cắt $F_1$, và một đường tròn $a_2$ như thế trong $F_2$. Hãy nối chúng bằng một dải hẹp cắt ngang $M$ một lần. Hai đường tròn bỏ đi hai đầu của dải, cùng với hai cạnh dài của dải, tạo thành một đường tròn $N$. Nó gặp $M$ tại hai điểm, mỗi điểm ở một cạnh của dải. Vì $M$ là biên của $F_1$, lớp của nó bằng $0$, và $I(M, N) = 0$. Vậy các dấu ngược nhau. Với các định hướng thích hợp, $[N] = [a_1] + [a_2]$, vì xích $N - a_1 - a_2$ là biên của dải, sai khác một dấu.

*Không có phép đẳng luân.* Giả sử $\Phi_1(M) \cap N = \emptyset$ với một phép đẳng luân $\Phi$ của $F$. Khi đó $N' = \Phi_1^{-1}(N)$ không gặp $M$. Nó liên thông, nên nó nằm trong $F_1$ hoặc trong $F_2$. Lớp của nó bằng $[N]$, vì $\Phi_1$ đồng luân với ánh xạ đồng nhất. Nhưng $H_1(F) = H_1(F_1) \oplus H_1(F_2)$, và $[N]$ có các thành phần $[a_1] \neq 0$ và $[a_2] \neq 0$. Vậy $[N]$ không nằm trong hạng tử nào của hai hạng tử. Đây là một mâu thuẫn.

*Giả thiết.* Hai điểm cắt $N$ thành một cung trong $F_1$ và một cung trong $F_2$. Hãy đóng một trong hai cung lại bằng một cung $C$ của $M$. Vòng này đồng điều với $\pm a_1$ hoặc với $\pm a_2$, vì $[M] = 0$. Vậy nó không co rút được trong $F$, và không có đĩa nào giữa các cung.
:::

::: solution exr:hcob-schoenflies
*Hai phần.* Cho $\tau$ là một cung ngắn cắt ngang $S$ một lần, một cách hoành. Giả sử một đường đi trong $S^n \setminus S$ nối hai đầu của nó. Cùng nhau, chúng tạo thành một vòng gặp $S$ tại một điểm. Nhưng vòng này co rút được trong $S^n$, nên số giao modulo $2$ của nó với $S$ bằng $0$. Đây là một mâu thuẫn. Vậy ở gần mỗi điểm, hai phía của $S$ thuộc các thành phần khác nhau của $S^n \setminus S$. Phân thớ pháp của $S$ là một phân thớ đường thẳng trên một không gian đơn liên, nên nó tầm thường, và $S$ có hai phía. Mỗi thành phần của phần bù có các điểm ở gần $S$. Vậy có đúng hai thành phần. Gọi $M_1$ và $M_2$ là các bao đóng của chúng, là các đa tạp compact có biên $S$.

*Các nhóm.* Mặt cầu $S$ đơn liên. Theo @thm:svk-van-kampen, với các vành cổ nhỏ, $\pi_1(M_1) * \pi_1(M_2) \cong \pi_1(S^n) = 1$. Vậy cả hai nhóm đều tầm thường.

*Đồng điều.* Dãy Mayer-Vietoris có phần
$$ H_{k+1}(S^n) \to H_k(S) \to H_k(M_1) \oplus H_k(M_2) \to H_k(S^n) . $$
Khi $1 \leq k \leq n - 2$, nhóm thứ hai và nhóm thứ tư bằng $0$, nên $H_k(M_i) = 0$. Khi $k = n - 1$, nhóm cuối cùng bằng $0$, nên $H_{n-1}(S)$ được ánh xạ lên toàn bộ tổng. Nhưng lớp cơ bản của $S = \partial M_i$ là biên của lớp cơ bản của $M_i$. Vậy nó đi đến $0$ trong cả hai nhóm, và $H_{n-1}(M_i) = 0$. Cuối cùng $H_n(M_i) = 0$, vì $M_i$ có biên. Vậy $M_i$ có đồng điều của một điểm.

*Kết thúc.* Cả $M_i$ và $\partial M_i \cong S^{n-1}$ đơn liên, và $n \geq 6$. Theo @thm:hcob-disc, $M_i \cong D^n$.
:::

::: solution exr:hcob-no-one-handles
1. Lấy hai đĩa rời nhau $B_1$ và $B_2$ trong $M$, và gọi $W$ là phần còn lại sau khi bỏ các phần trong của chúng. Như trong @exr:hcob-minus-disc, $W$ đơn liên. Hai đầu của nó là các mặt cầu có số chiều $n - 1 \geq 4$, nên chúng liên thông. Theo @prop:hcob-index-0-1, $W$ có một phân tích với các chỉ số nằm giữa $2$ và $n - 2$. Với $B_1$ là 0-quai và $B_2$ là $n$-quai, ta được một phân tích của $M$.
2. Các số quai là $c_0 = 1$, $c_2$, $c_3$, $c_5 = 1$. Một đa tạp đóng có số chiều lẻ có đặc trưng Euler bằng $0$ (@prop:pdual-odd-euler). Vậy $1 + c_2 - c_3 - 1 = 0$, và $c_2 = c_3$. Vì $C_1 = 0$, ta có $H_2(M) = C_2 / D_3 C_3$. Đây là đối hạt nhân của ma trận vuông $D_3$.
3. Sai khác một đồng luân, $M$ là một điểm cùng với các ô có số chiều ít nhất là $2$ (@lem:hndl-core). Một không gian có được từ một điểm bằng các ô có số chiều ít nhất là $2$ thì liên thông, và nhóm cơ bản của nó là một nhóm thương của nhóm tầm thường (@thm:svk-attach-cell, @prop:svk-higher-cells).
:::

::: solution exr:hcob-with-boundary
Ta đi qua từng bước và nêu những điều thay đổi. Một *mức* bây giờ là một đa tạp compact có biên $\partial V$, và không có gì xảy ra ở gần biên này.

*Phân tích quai.* Lấy một hàm Morse $f \colon W \to [0, 1]$ bằng $0$ trên $V$ và bằng $1$ trên $V'$, và là tọa độ thứ hai trên $Q$. Để có nó, hãy bắt đầu với hàm này ở gần $Q$, mở rộng nó, và làm cho nó thành một hàm Morse bằng một thay đổi ở xa biên. Trường kiểu gradient tiếp xúc với $Q$. Vậy $W$ là $V \times [0, 1]$ cùng với các quai được gắn trong phần trong của các mức, và $Q$ là một phần của vành cổ.

*Tôpô.* Phần trong của một mức là một đa tạp không có biên và có cùng nhóm cơ bản với mức đó. Vậy @prop:trnv-complement, @lem:hcob-levels, thủ thuật Whitney và @lem:hcob-circles được dùng trong các phần trong. Mọi phép đẳng luân ở đó đều có giá compact. Định lý khử thứ nhất chỉ làm thay đổi một lân cận của một quả cầu trong phần trong.

*Đồng điều.* Các ma trận tính $H_*(W, V)$ như trước. Với phân tích đối ngẫu, đối ngẫu lại có dạng $H_k(W, V') \cong H^{n-k}(W, V)$. Chứng minh bằng các ma trận @eq:hndl-dual-matrix không thay đổi, vì mọi quai nằm trong phần trong. Để kiểm tra với định lý tổng quát: $V \cup Q$ có $V$ là một co rút biến dạng.

*Kết thúc.* Các Bước từ 1 đến 4 trong chứng minh của định lý h-cobordism bây giờ cho một phân tích không có quai. Dòng của trường cho một vi phôi $W \cong V \times [0, 1]$, và trên $Q$ nó đi theo các đoạn $x \times [0, 1]$. Vậy nó mở rộng vi phôi đã cho của $Q$. Biên $\partial V$ có thể có bao nhiêu thành phần cũng được. Chứng minh không bao giờ dùng các đường đi trong $\partial V$.

Về các chi tiết, xem [@kosinski1993, Chương 8].
:::

::: solution exr:hcob-mazur
1. Đa tạp $S^1 \times D^3$ là một đường tròn sai khác một đồng luân. Theo @lem:hndl-core, sai khác một đồng luân, $M$ là đường tròn này cùng với một 2-ô. Ánh xạ dán $K \to S^1 \times D^3$ đồng luân với ánh xạ đồng nhất của đường tròn. Vậy $M$ tương đương đồng luân với $D^2$, và nó co rút được. Nói riêng, $M$ định hướng được. Theo @exr:hcob-contractible, $\partial M$ có đồng điều của $S^3$.
2. Đa tạp $S^1 \times D^3$ là $D^4$ cùng với một 1-quai, và mặt cầu đai của quai này là $\mathrm{pt} \times S^2$. Đường tròn $S^1 \times \mathrm{pt}$ gặp nó tại một điểm, một cách hoành. Theo @thm:hcob-first-cancellation, $M \cong D^4$, dù khung pháp là gì.
3. Đường tròn $K$ của [@mazur1961] chạy qua 1-quai ba lần, hai lần theo một chiều và một lần theo chiều kia, và nó móc với chính nó. Mazur chứng tỏ với một khung pháp rằng nhóm của $\partial M$ không tầm thường. Laudenbach chứng tỏ nhiều hơn [@laudenbach1979]. Nếu $K$ gặp một mặt cầu $\mathrm{pt} \times S^2$ nào đó tại nhiều nhất ba điểm và không đẳng luân với $S^1 \times \mathrm{pt}$ thì nhóm này không tầm thường, dù khung pháp là gì. Ông chứng tỏ rằng đường tròn của Mazur thuộc loại này. Ta không nhắc lại các chứng minh này. Biên của $D^4$ là $S^3$, và $S^3$ đơn liên. Một đồng phôi giữa các đa tạp biến biên thành biên (@cor:exc-boundary), nên $M$ không đồng phôi với $D^4$.
4. Đa tạp $M \times [0, 1]$, với các góc đã được làm trơn, là $S^1 \times D^4$ cùng với một 2-quai dọc theo $K$, bây giờ nằm trong biên $S^1 \times S^3$ có số chiều $4$. Theo @lem:hcob-circles, $K$ đẳng luân với $S^1 \times \mathrm{pt}$ trong đa tạp này. Như trong phần 2, hai quai khử lẫn nhau, và kết quả là $D^5$. Số chiều của $M \times [0, 1]$ là $5$, nên @thm:hcob-disc không áp dụng được. Nhưng chỉ có một cặp quai, và định lý khử thứ nhất không có điều kiện nào về số chiều.
:::

::: solution exr:hcob-random-matrices
Tất cả 500 ma trận đều đạt đến ma trận đơn vị, và mỗi danh sách đều qua được @alg:hcob-check. Bảng trong @sec:hcob-computing có các giá trị của chúng tôi. Số dòng trung bình tăng từ $3.5$ với cỡ $2$ đến $67.1$ với cỡ $8$, tức là với tốc độ vào khoảng $c^2$.

Lúc đầu, các phần tử lớn nhất có hai hoặc ba chữ số. Trong quá trình tính, chúng lớn lên theo cỡ: với cỡ $4$ lên đến bốn chữ số, với cỡ $8$ lên đến mười chữ số. Lý do là Bước 4. Bước này trừ đi một bội lớn của cột $k$, và các hàng ở dưới hàng $k$ nhận bội này của các phần tử của cột $k$. Các số của bạn phụ thuộc vào các số ngẫu nhiên. Độ lớn của các phần tử sẽ tương tự.

Hàm `TestRandom` trong `examples/G9/hcobordism` thực hiện thí nghiệm này.
:::

::: solution exr:hcob-lean-matrices
Ma trận $S$ là tích của ba ma trận sơ cấp, và bản thân $T$ là một ma trận sơ cấp. Vậy bao đóng chứa cả hai phần tử sinh mà Mathlib biết. Đẳng thức cho $S$ là danh sách gồm ba phép trượt cho ma trận $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. Mọi ma trận ở đây có các phần tử là các số nguyên cố định, nên `decide` chứng minh được các đẳng thức giữa chúng.

```lean
import Mathlib.LinearAlgebra.Matrix.FixedDetMatrices

open Matrix ModularGroup Subgroup
open scoped MatrixGroups

def upper (m : ℤ) : SL(2, ℤ) := ⟨!![1, m; 0, 1], by simp [Matrix.det_fin_two]⟩

def lower (m : ℤ) : SL(2, ℤ) := ⟨!![1, 0; m, 1], by simp [Matrix.det_fin_two]⟩

theorem S_eq : S = upper (-1) * lower 1 * upper (-1) := by
  decide

theorem slides_generate :
    closure {upper 1, lower 1} = (⊤ : Subgroup SL(2, ℤ)) := by
  have hU : upper 1 ∈ closure {upper 1, lower 1} := subset_closure (by simp)
  have hL : lower 1 ∈ closure {upper 1, lower 1} := subset_closure (by simp)
  have hi : upper (-1) = (upper 1)⁻¹ := eq_inv_of_mul_eq_one_left (by decide)
  have hT : T = upper 1 := by decide
  rw [eq_top_iff, ← SpecialLinearGroup.SL2Z_generators, closure_le]
  rintro A (rfl | rfl)
  · rw [S_eq, hi]
    exact mul_mem (mul_mem (inv_mem hU) hL) (inv_mem hU)
  · rw [hT]
    exact hU
```
:::
