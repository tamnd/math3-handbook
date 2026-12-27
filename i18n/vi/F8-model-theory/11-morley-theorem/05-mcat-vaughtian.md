---
title: "Hai cỡ cùng một lúc"
source: content/F8-model-theory/11-morley-theorem/05-mcat-vaughtian.md
source_hash: "43971825"
translator: agent
reviewed_by: ""
---

Trong một mô hình cỡ $\aleph_1$ có hai lớp vô hạn, một lớp có thể đếm được. Khi đó một tập định nghĩa được vô hạn có cỡ nhỏ hơn mô hình. Một lý thuyết có tính chất này không thể phạm trù ở cỡ $\aleph_1$, vì nó cũng có một mô hình mà trong đó mọi tập định nghĩa được vô hạn đều lớn. Mục này và mục tiếp theo biến nhận xét ấy thành một chứng minh cho mọi cỡ không đếm được. Bước đầu tiên thay từ “nhỏ hơn” bằng một điều kiện không nhắc đến cỡ.

::: definition def:mcat-vaughtian-pair (Cặp Vaught)
Cho $T$ là một lý thuyết đầy đủ. Một **cặp Vaught** (Vaughtian pair) của $T$ gồm hai mô hình $\mathfrak{M} \preccurlyeq \mathfrak{N}$ của $T$ với $M \neq N$, sao cho với một $\mathcal{L}(M)$-công thức $\varphi(x)$ nào đó theo $n \geq 1$ biến, tập $\varphi(\mathfrak{M})$ là vô hạn và $\varphi(\mathfrak{N}) = \varphi(\mathfrak{M})$.
:::

Vậy mô hình lớn lên từ $\mathfrak{M}$ tới $\mathfrak{N}$, còn tập vô hạn do $\varphi$ định nghĩa không có thêm phần tử mới nào. Một tập định nghĩa được hữu hạn thì không bao giờ lớn lên, vì số phần tử của nó là một phần của lý thuyết của $\mathfrak{M}$ có kèm các tên. Đó là lý do $\varphi(\mathfrak{M})$ phải vô hạn.

::: example ex:mcat-pair-classes (Một cặp cho hai lớp)
Cho $\mathfrak{M}$ là mô hình đếm được có hai lớp vô hạn $C_0$ và $C_1$, và cho $\mathfrak{N}$ là $\mathfrak{M}$ thêm một điểm mới $c$ trong lớp $C_1$. Ta chỉ ra $\mathfrak{M} \preccurlyeq \mathfrak{N}$ bằng tiêu chuẩn Tarski-Vaught. Nếu $\mathfrak{N} \models \psi(c, b)$ với $b$ trong $M$, ta lấy $c' \in C_1$ không phải là một thành phần của $b$. Ánh xạ đổi chỗ $c$ và $c'$ là một tự đẳng cấu của $\mathfrak{N}$ giữ cố định $b$, nên $\mathfrak{N} \models \psi(c', b)$. Bây giờ cho $a \in C_0$. Công thức $x \mathrel{E} a$ định nghĩa $C_0$ trong cả hai mô hình. Vậy $\mathfrak{M} \preccurlyeq \mathfrak{N}$ là một cặp Vaught, như trong @fig:mcat-vaughtian.
:::

::: figure fig:mcat-vaughtian {fig=f8-mcat-vaughtian width=0.95}
Bên trái là cặp trong ví dụ: lớp $C_1$ có thêm điểm mới $c$, còn lớp $C_0$ giữ nguyên. Bên phải là một cặp trong trường hợp tổng quát: $\mathfrak{N}$ lớn hơn $\mathfrak{M}$, nhưng tập vô hạn do $\varphi$ định nghĩa nằm bên trong $\mathfrak{M}$. Các lớp là vô hạn, và hình vẽ cho thấy năm điểm của mỗi lớp.
:::

Không có cặp nào như vậy đối với $\operatorname{ACF}_0$. Một tập con định nghĩa được vô hạn của $K^n$ có hình chiếu vô hạn lên một tọa độ nào đó. Hình chiếu này có phần bù hữu hạn trong $K$, nên mọi phần tử mới của trường đều thuộc nó, và tập ban đầu có thêm một bộ mới.

::: theorem thm:mcat-two-cardinal (Một mô hình lớn có một tập định nghĩa được vô hạn đếm được)
Cho $T$ là một lý thuyết đầy đủ có mô hình vô hạn trong một ngôn ngữ đếm được và có một cặp Vaught. Khi đó có một mô hình $\mathfrak{K}$ của $T$ cỡ $\aleph_1$ và một $\mathcal{L}(K)$-công thức $\varphi$ sao cho $\varphi(\mathfrak{K})$ là vô hạn đếm được.
:::

Sau một bước chuẩn bị, chứng minh có bốn bước. Ta làm cho cặp trở thành đếm được. Ta làm cho cả hai mô hình trở thành thuần nhất với cùng các kiểu, để chúng đẳng cấu với nhau. Khi đó ta có thể đặt một bản sao của cặp lên trên chính nó $\omega_1$ lần.

::: proof
Cho $\mathfrak{M} \preccurlyeq \mathfrak{N}$ là một cặp Vaught với công thức $\varphi(x, a)$ và bộ hữu hạn $a$ trong $M$.

**Bước 0: tên cho các tham số.** Ta thêm vào ngôn ngữ các hằng cho các thành phần của $a$, và thay $T$ bằng $\operatorname{Th}(\mathfrak{M}_a)$. Lý thuyết này đầy đủ, ngôn ngữ vẫn đếm được, và $\mathfrak{M}_a \preccurlyeq \mathfrak{N}_a$ là một cặp Vaught của nó. Vậy ta có thể giả sử rằng $\varphi(x)$ là một $\mathcal{L}$-công thức. Cuối cùng ta quên các tên đi, và $a$ trở thành một bộ tham số trong $\mathfrak{K}$.

**Bước 1: một cặp đếm được.** Gọi $\mathcal{L}_P$ là $\mathcal{L}$ thêm một vị từ một ngôi mới $P$. Gọi $(\mathfrak{N}, M)$ là $\mathcal{L}_P$-cấu trúc mở rộng ngôn ngữ của $\mathfrak{N}$ với $P = M$. Với một $\mathcal{L}$-công thức $\psi$, gọi $\psi^P$ là công thức mà trong đó mọi lượng từ chạy trên $P$. Với $b$ trong $M$, ta có $(\mathfrak{N}, M) \models \psi^P(b)$ khi và chỉ khi $\mathfrak{M} \models \psi(b)$. Vậy các tính chất sau được diễn đạt bằng các $\mathcal{L}_P$-câu đúng trong $(\mathfrak{N}, M)$:

- tập $P$ chứa các hằng và đóng đối với các hàm của $\mathcal{L}$;
- ta có $\forall y \in P \; (\psi^P(y) \leftrightarrow \psi(y))$ với mỗi $\mathcal{L}$-công thức $\psi(y)$, nên $P$ là một cấu trúc con sơ cấp;
- có phần tử không thuộc $P$;
- mỗi nghiệm của $\varphi$ có mọi thành phần thuộc $P$, và $\varphi$ có ít nhất $k$ nghiệm, với mỗi $k \in \mathbb{N}$.

Gọi $\Sigma$ là tập các câu này cùng với $T$. Một mô hình của $\Sigma$ là một cặp Vaught của $T$ với công thức $\varphi$. Theo @thm:mstr-downward, có một cấu trúc con sơ cấp đếm được $(\mathfrak{N}_0, M_0)$ của $(\mathfrak{N}, M)$, và nó là một mô hình của $\Sigma$.

**Bước 2: các mô hình thuần nhất với cùng các kiểu.** Ta xây dựng một xích các $\mathcal{L}_P$-cấu trúc đếm được
$$ (\mathfrak{N}_0, M_0) \preccurlyeq (\mathfrak{N}_1, M_1) \preccurlyeq (\mathfrak{N}_2, M_2) \preccurlyeq \cdots . $$
Giả sử đã có $(\mathfrak{N}_i, M_i)$. Ta viết ra một số đếm được các tập công thức và chỉ ra rằng mỗi tập là một kiểu bộ phận trong $(\mathfrak{N}_i, M_i)$.

1. Với mỗi bộ $b$ trong $N_i$, ta lấy tập các công thức $\psi^P(x)$ với $\mathfrak{N}_i \models \psi(b)$, cùng với $P(x_j)$ cho mỗi thành phần $x_j$ của $x$. *Hữu hạn công thức trong số đó có một nghiệm chung:* gọi $\psi$ là hội của hữu hạn công thức $\psi_k$. Khi đó $\mathfrak{N}_i \models \exists x \, \psi$, nên $\mathfrak{M}_i \models \exists x \, \psi$. Một nghiệm trong $M_i$ thỏa mãn các công thức $\psi_k^P$.
2. Với mọi bộ hữu hạn $b, c$ trong $M_i$ có cùng kiểu trong $\mathfrak{M}_i$ và với mỗi $d \in M_i$, ta lấy tập các công thức $\psi^P(x, c)$ với $\mathfrak{M}_i \models \psi(d, b)$, cùng với $P(x)$. *Hữu hạn công thức có một nghiệm chung:* $\mathfrak{M}_i \models \exists x \, \psi(x, b)$ với hội $\psi$ của chúng, còn $b$ và $c$ có cùng kiểu. Vậy $\mathfrak{M}_i \models \exists x \, \psi(x, c)$.
3. Với mọi bộ hữu hạn $b, c$ trong $N_i$ có cùng kiểu trong $\mathfrak{N}_i$ và với mỗi $d \in N_i$, ta lấy tập các công thức $\psi(x, c)$ với $\mathfrak{N}_i \models \psi(d, b)$. Hữu hạn công thức có một nghiệm chung, vì cùng lý do.

Số các bộ hữu hạn là đếm được, nên số các kiểu bộ phận này cũng là đếm được. Theo phần 2 của @prop:mtyp-realize, một mở rộng sơ cấp đếm được $(\mathfrak{N}_{i+1}, M_{i+1})$ thực hiện tất cả các kiểu bộ phận ấy.

Gọi $(\mathfrak{N}', M')$ là hợp của xích. Nó là một mở rộng sơ cấp của mỗi cấu trúc trong xích (@thm:mstr-elementary-chain), nên nó là một mô hình đếm được của $\Sigma$. Ta cũng có $\mathfrak{M}_i \preccurlyeq \mathfrak{M}'$ và $\mathfrak{N}_i \preccurlyeq \mathfrak{N}'$ với mỗi $i$.

*Mô hình $\mathfrak{M}'$ là thuần nhất.* Cho $b, c$ là các bộ hữu hạn trong $M'$ có cùng kiểu, và cho $d \in M'$. Tất cả các phần tử này thuộc một $M_i$ nào đó. Theo mục 2 của danh sách, có $e \in M_{i+1}$ với $\operatorname{tp}(e, c) = \operatorname{tp}(d, b)$. Tương tự, $\mathfrak{N}'$ là thuần nhất, theo mục 3 của danh sách.

*Cùng các kiểu.* Một bộ trong $M'$ có cùng một kiểu trong $\mathfrak{M}'$ và trong $\mathfrak{N}'$. Một bộ $b$ trong $N'$ nằm trong một $N_i$ nào đó, và theo mục 1 của danh sách, có một bộ trong $M_{i+1}$ có cùng kiểu với $b$. Vậy cùng những kiểu ấy được thực hiện trong cả hai mô hình, và $\mathfrak{M}' \cong \mathfrak{N}'$ theo @prop:mtyp-homogeneous-unique.

**Bước 3: một xích độ dài $\omega_1$.** Ta viết $\mathfrak{M} \preccurlyeq \mathfrak{N}$ cho cặp $\mathfrak{M}' \preccurlyeq \mathfrak{N}'$ của bước 2. Ta xây dựng một xích sơ cấp $(\mathfrak{M}_\alpha)_{\alpha < \omega_1}$ gồm các $\mathcal{L}$-cấu trúc với $\mathfrak{M}_0 = \mathfrak{M}$ sao cho $\mathfrak{M}_\alpha \cong \mathfrak{M}$, $\varphi(\mathfrak{M}_\alpha) = \varphi(\mathfrak{M})$ và $M_\alpha \neq M_{\alpha + 1}$.

*Số kế tiếp.* Cho $g \colon \mathfrak{M} \to \mathfrak{M}_\alpha$ là một đẳng cấu. Ta thêm vào $M_\alpha$ các phần tử mới thay cho các phần tử của $N \setminus M$. Như vậy ta có một cấu trúc $\mathfrak{M}_{\alpha + 1} \succcurlyeq \mathfrak{M}_\alpha$ và một đẳng cấu $h \colon \mathfrak{N} \to \mathfrak{M}_{\alpha + 1}$ mở rộng $g$. Khi đó $\mathfrak{M}_{\alpha + 1} \cong \mathfrak{N} \cong \mathfrak{M}$. Hơn nữa $\varphi(\mathfrak{M}_{\alpha + 1}) = h(\varphi(\mathfrak{N})) = h(\varphi(\mathfrak{M})) = \varphi(\mathfrak{M}_\alpha)$.

*Số giới hạn.* Cho $\lambda < \omega_1$ là một số thứ tự giới hạn, và gọi $\mathfrak{M}_\lambda$ là hợp của các $\mathfrak{M}_\alpha$ với $\alpha < \lambda$. Hợp này đếm được, và là một mở rộng sơ cấp của mỗi $\mathfrak{M}_\alpha$. Mỗi bộ hữu hạn trong $M_\lambda$ nằm trong một $M_\alpha$ nào đó, và $\mathfrak{M}_\alpha \cong \mathfrak{M}$ là thuần nhất. Vậy $\mathfrak{M}_\lambda$ là thuần nhất, và nó thực hiện cùng những kiểu mà $\mathfrak{M}$ thực hiện. Theo @prop:mtyp-homogeneous-unique, ta có $\mathfrak{M}_\lambda \cong \mathfrak{M}$. Một phần tử của $\varphi(\mathfrak{M}_\lambda)$ thuộc $\varphi(\mathfrak{M}_\alpha) = \varphi(\mathfrak{M})$ với một $\alpha$ nào đó.

**Bước 4: hợp.** Gọi $\mathfrak{K}$ là hợp của toàn bộ xích. Đó là một mô hình của $T$. Mỗi bước thêm một phần tử, và mỗi $M_\alpha$ đếm được, nên $\lvert K \rvert = \aleph_1$. Còn $\varphi(\mathfrak{K}) = \varphi(\mathfrak{M})$ là đếm được và vô hạn.
:::

@fig:mcat-two-cardinal cho thấy xích của bước 3.

::: figure fig:mcat-two-cardinal {fig=f8-mcat-two-cardinal width=0.95}
Xích có độ dài $\omega_1$. Mỗi bước đặt một bản sao của cặp lên trên mô hình vừa có, và mỗi mô hình của xích đẳng cấu với mô hình đầu tiên. Tại một số thứ tự giới hạn, hợp cũng đẳng cấu với mô hình đầu tiên. Tập của $\varphi$ là như nhau trong tất cả các mô hình. Hình vẽ bỏ qua phần lớn các số thứ tự giữa $\omega$ và $\omega_1$.
:::

Chứng minh không dùng việc $T$ là ω-ổn định. Các bước giới hạn là lý do của bước 2: hợp của các mô hình thuần nhất đếm được, thực hiện cùng những kiểu cố định, vẫn chính là mô hình ấy. Nhờ đó xích đi tiếp được sau $\omega$. Sau $\omega_1$ bước, các mô hình không còn đếm được nữa, và lập luận chấm dứt. Với các cỡ lớn hơn, ta cần một ý tưởng khác.

::: check chk:mcat-vaughtian

1. Cho $\mathfrak{M}$ là một mô hình với $\varphi(\mathfrak{M})$ hữu hạn. Vì sao $\varphi(\mathfrak{N}) = \varphi(\mathfrak{M})$ với mỗi $\mathfrak{N} \succcurlyeq \mathfrak{M}$?
2. Hãy nêu một cặp Vaught của lý thuyết của một quan hệ tương đương có vô hạn lớp, tất cả đều vô hạn.
3. Mục nào trong danh sách của bước 2 làm cho $\mathfrak{M}'$ và $\mathfrak{N}'$ thực hiện cùng những kiểu như nhau?
4. Vì sao xích của bước 3 không đi tiếp tới một mô hình cỡ $\aleph_2$?
:::
