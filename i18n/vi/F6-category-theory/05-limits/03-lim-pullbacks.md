---
title: Tích thớ và đối tích thớ
source: content/F6-category-theory/05-limits/03-lim-pullbacks.md
source_hash: "04fc8da9"
translator: agent
reviewed_by: ""
---

Tích của $X$ và $Y$ lấy mọi cặp. Ta thường chỉ muốn các cặp khớp nhau ở một chỗ nào đó: các điểm $x$ và $y$ với $f(x) = g(y)$ cho hai ánh xạ $f \colon X \to Z$ và $g \colon Y \to Z$. Đây là một tích thớ. Khái niệm đối ngẫu của nó dán hai vật dọc theo một vật thứ ba, và cho ra các tổng nêm và các không gian dán của G1.

## Tích thớ

::: definition def:lim-pullback (Tích thớ và đối tích thớ)
Cho $f \colon X \to Z$ và $g \colon Y \to Z$ là các cấu xạ của một phạm trù. Một **hình vuông tích thớ** của $f$ và $g$ là một vật $P$ cùng các cấu xạ $p_1 \colon P \to X$ và $p_2 \colon P \to Y$ sao cho $f \circ p_1 = g \circ p_2$, và sao cho điều sau đây đúng. Với mỗi $T$ có các cấu xạ $a \colon T \to X$ và $b \colon T \to Y$ với $f \circ a = g \circ b$, có đúng một $u \colon T \to P$ với $p_1 \circ u = a$ và $p_2 \circ u = b$.

Một cách đối ngẫu, cho $f \colon A \to B$ và $g \colon A \to C$. Một **hình vuông đối tích thớ** của $f$ và $g$ là một vật $S$ cùng các cấu xạ $j_1 \colon B \to S$ và $j_2 \colon C \to S$ sao cho $j_1 \circ f = j_2 \circ g$. Ngoài ra, mỗi cặp $b \colon B \to T$, $c \colon C \to T$ với $b \circ f = c \circ g$ phải phân tích được thành $b = v \circ j_1$ và $c = v \circ j_2$ với đúng một $v \colon S \to T$.
:::

::: lean def:lim-pullback
:::

Ta viết $X \times_Z Y$ cho vật $P$, và gọi nó là tích thớ của $f$ và $g$. Ta viết $B \sqcup_A C$ cho vật $S$. Trong hình vẽ, một dấu góc nhỏ tại $P$ cho biết hình vuông là một tích thớ. @fig:lim-pullback vẽ hình vuông này và một tích thớ của các tập hữu hạn.

::: figure fig:lim-pullback {fig=f6-lim-pullback width=0.9}
Trái: hình vuông tích thớ của $f \colon X \to Z$ và $g \colon Y \to Z$, với dấu góc tại $X \times_Z Y$. Một cặp $a \colon T \to X$, $b \colon T \to Y$ với $f a = g b$ phân tích qua nó bởi đúng một ánh xạ, vẽ nét đứt. Phải: $X = \{0, 1, 2, 3\}$, $Y = \{0, 1, 2\}$ và $Z = \{0, 1\}$, với $f$ và $g$ là phép lấy số dư mod $2$. Tích thớ là tập các cặp $(x, y)$ với $f(x) = g(y)$, tức sáu điểm màu nhấn của lưới $X \times Y$. Chương trình tính nó, và kiểm tra tính chất của nó với mọi cặp ánh xạ từ các tập $T$ có nhiều nhất hai phần tử.
:::

::: example ex:lim-pullbacks (Tích thớ của các tập)
1. *Tích thớ.* Trong $\mathsf{Set}$, tập $X \times_Z Y = \{(x, y) \in X \times Y : f(x) = g(y)\}$ cùng hai phép chiếu là một tích thớ. Chứng minh giống như ở @ex:lim-equalizers: nó là bộ cân bằng của $f \circ p_1$ và $g \circ p_2$ trên $X \times Y$. Trong $\mathsf{Grp}$ nó là một nhóm con của tích trực tiếp, và trong $\mathsf{Top}$ nó là một không gian con của không gian tích.
2. *Thớ.* Cho $Y = \{z\}$ là một điểm của $Z$, với $g$ là phép bao hàm của nó. Khi đó $X \times_Z Y$ là tập các cặp $(x, z)$ với $f(x) = z$, một bản sao của thớ $f^{-1}(z)$. Đây là lý do của tên gọi.
3. *Nghịch ảnh và giao.* Cho $g$ là phép bao hàm của một tập con $Y \subseteq Z$. Khi đó $X \times_Z Y$ là một bản sao của nghịch ảnh $f^{-1}(Y)$, với $p_1$ là phép bao hàm của nó. Nếu $f$ cũng là một phép bao hàm $X \subseteq Z$, tích thớ là $X \cap Y$.
4. *Tích.* Nếu $Z$ là vật cuối, thì $f \circ a = g \circ b$ đúng với mọi $a$ và $b$, và một tích thớ là một tích $X \times Y$.
:::

Với các ánh xạ chẵn lẻ của @fig:lim-pullback, các cặp $(x, y)$ với $x \equiv y \pmod 2$ là $(0, 0)$, $(0, 2)$, $(2, 0)$, $(2, 2)$, $(1, 1)$ và $(3, 1)$. Tổng quát, $|X \times_Z Y| = \sum_{z \in Z} |f^{-1}(z)| \, |g^{-1}(z)|$, ở đây là $2 \cdot 2 + 2 \cdot 1 = 6$.

## Bổ đề dán

Các hình vuông tích thớ ghép với nhau tốt. Xét hai hình vuông đặt cạnh nhau, như trong @fig:lim-pasting:
$$ \begin{array}{ccccc} A & \xrightarrow{\ a\ } & B & \xrightarrow{\ b\ } & C \\ \downarrow x & & \downarrow y & & \downarrow z \\ D & \xrightarrow{\ d\ } & E & \xrightarrow{\ e\ } & F \end{array} $$
Giả sử cả hai hình vuông đều giao hoán, $y \circ a = d \circ x$ và $z \circ b = e \circ y$. Khi đó hình chữ nhật bên ngoài cũng giao hoán, với cạnh trên $b \circ a$ và cạnh dưới $e \circ d$.

::: proposition prop:lim-pasting (Bổ đề dán)
Trong biểu đồ trên, giả sử hình vuông bên phải là một tích thớ. Khi đó hình vuông bên trái là một tích thớ khi và chỉ khi hình chữ nhật bên ngoài là một tích thớ.
:::

::: proof
Trước hết, cho hình vuông bên trái là một tích thớ. Cho $s \colon T \to D$ và $t \colon T \to C$ thỏa mãn $e \circ d \circ s = z \circ t$. Cặp $d \circ s$, $t$ giao hoán trên $F$, và hình vuông bên phải là một tích thớ. Nên có đúng một $m \colon T \to B$ với $y \circ m = d \circ s$ và $b \circ m = t$. Cặp $s$, $m$ giao hoán trên $E$, nên có đúng một $n \colon T \to A$ với $x \circ n = s$ và $a \circ n = m$. Khi đó $x \circ n = s$ và $b \circ a \circ n = t$, nên $n$ là một phép phân tích. Nếu $n'$ là một phép phân tích khác, thì $a \circ n'$ thỏa mãn hai phương trình của $m$, nên $a \circ n' = m$, và khi đó $n' = n$ theo hình vuông bên trái.

Bây giờ cho hình chữ nhật bên ngoài là một tích thớ. Cho $s \colon T \to D$ và $m \colon T \to B$ thỏa mãn $d \circ s = y \circ m$. Khi đó $e \circ d \circ s = e \circ y \circ m = z \circ b \circ m$. Nên có đúng một $n \colon T \to A$ với $x \circ n = s$ và $b \circ a \circ n = b \circ m$. Ta cần $a \circ n = m$. Cả $a \circ n$ và $m$ đều là các cấu xạ $T \to B$, có cùng hợp thành với $b$, và có cùng hợp thành với $y$, vì $y \circ a \circ n = d \circ x \circ n = d \circ s = y \circ m$. Hình vuông bên phải là một tích thớ, nên phép phân tích của cặp $(d \circ s, b \circ m)$ qua $B$ là duy nhất, và $a \circ n = m$. Một $n'$ thứ hai với $x \circ n' = s$ và $a \circ n' = m$ cũng thỏa mãn các phương trình của hình chữ nhật, nên $n' = n$.
:::

::: lean prop:lim-pasting
:::

::: figure fig:lim-pasting {fig=f6-lim-pasting width=0.85}
Bổ đề dán. Trái: hai hình vuông đặt cạnh nhau, mỗi hình là một tích thớ, với các dấu góc tại $A$ và $B$. Phải: hình chữ nhật bên ngoài, khi đó cũng là một tích thớ. Chương trình lấy $300$ bộ ánh xạ ngẫu nhiên $d \colon D \to E$, $e \colon E \to F$ và $z \colon C \to F$ giữa các tập có nhiều nhất bốn phần tử. Nó dựng $B = E \times_F C$ và $A = D \times_E B$ dưới dạng các tập cặp, và kiểm tra rằng $(p, (q, r)) \mapsto (p, r)$ là một song ánh từ $A$ đến $D \times_F C$. Trên cùng dữ liệu đó, nó kiểm tra nửa còn lại: khi hình chữ nhật và hình vuông bên phải là tích thớ, hình vuông bên trái cũng là tích thớ.
:::

Bổ đề cần hình vuông bên phải là một tích thớ. Cho $C = E = F$ là một điểm, và cho $B$ gồm hai điểm, với $b$ và $y$ là các ánh xạ duy nhất. Cho $A = D$ là một điểm, với $x$ là ánh xạ đồng nhất và $a$ là một trong hai ánh xạ đến $B$. Hình chữ nhật bên ngoài là một tích thớ, vì $D \times_F C$ là một điểm. Hình vuông bên trái thì không, vì $D \times_E B$ có hai điểm.

Một ứng dụng đầu tiên của tích thớ: kéo lùi của một đơn cấu là một đơn cấu.

::: proposition prop:lim-mono-pullback (Tích thớ giữ nguyên đơn cấu)
Cho $g \colon Y \to Z$ là một đơn cấu, cho $f \colon X \to Z$ là một cấu xạ bất kỳ, và cho $(P, p_1, p_2)$ là một tích thớ của $f$ và $g$. Khi đó $p_1 \colon P \to X$ là một đơn cấu.
:::

::: proof
Cho $u, u' \colon T \to P$ thỏa mãn $p_1 \circ u = p_1 \circ u'$. Khi đó
$$ g \circ p_2 \circ u = f \circ p_1 \circ u = f \circ p_1 \circ u' = g \circ p_2 \circ u' . $$
Vì $g$ là một đơn cấu, ta có $p_2 \circ u = p_2 \circ u'$. Nên $u$ và $u'$ là hai phép phân tích của cặp $(p_1 \circ u, p_2 \circ u)$ qua $P$, và chúng bằng nhau.
:::

::: lean prop:lim-mono-pullback
:::

Trong $\mathsf{Set}$, điều này nói rằng nghịch ảnh của một tập con là một tập con, như trong @ex:lim-pullbacks. Mệnh đề đối ngẫu nói rằng đối tích thớ của một toàn cấu là một toàn cấu.

## Đối tích thớ

Một đối tích thớ dán $B$ và $C$ dọc theo các ảnh của $A$. Các cách dựng của @sec:lim-equalizers tính được nó: nó là bộ đối cân bằng của $\iota_1 \circ f$ và $\iota_2 \circ g$, hai cấu xạ từ $A$ đến đối tích $B \sqcup C$.

::: example ex:lim-pushouts (Đối tích thớ của các tập, các không gian và các nhóm)
1. *Tập.* Trong $\mathsf{Set}$, vật $B \sqcup_A C$ là thương của $B \sqcup C$ theo quan hệ tương đương sinh bởi $f(a) \sim g(a)$ với $a \in A$. Nếu $f$ và $g$ là các phép bao hàm của một tập con chung $A$, nó là hợp của $B$ và $C$ trong đó $A$ chỉ được tính một lần.
2. *Tổng nêm.* Cho $X$ và $Y$ là các không gian với các điểm $x_0$ và $y_0$, và cho $A = \{\ast\}$ đi đến $x_0$ và đến $y_0$. Đối tích thớ trong $\mathsf{Top}$ là thương của $X \sqcup Y$ dán $x_0$ với $y_0$. Đây là [[wedge-sum|tổng nêm]] $X \vee Y$ (G1, @def:spq-wedge). Với hai đường tròn, nó là hình số tám của @fig:lim-pushout.
3. *Không gian dán.* Cho $A \subseteq X$ đóng, và cho $f \colon A \to Y$ liên tục. Đối tích thớ của phép bao hàm $A \to X$ và của $f$ là thương của $X \sqcup Y$ theo $a \sim f(a)$. Đây là [[adjunction-space|không gian dán]] $X \cup_f Y$ (G1, @def:spq-adjunction). Gắn một đĩa vào một không gian dọc theo đường tròn biên của đĩa là một đối tích thớ thuộc loại này.
4. *Nhóm.* Cho $f \colon H \to G$ và $g \colon H \to K$ là các đồng cấu. Đối tích thớ trong $\mathsf{Grp}$ là thương của tích tự do $G \ast K$ theo bao đóng chuẩn tắc của các phần tử $f(h) g(h)^{-1}$. Nó là tích tự do của $G$ và $K$ hợp nhất trên $H$, ký hiệu là $G \ast_H K$. Nếu $H$ tầm thường, nó là $G \ast K$.
:::

Đối tích thớ của các nhóm là đại số của phép dán. Định lý Van Kampen trong G5 nói rằng nhóm cơ bản của hợp của hai tập mở liên thông đường là một đối tích thớ thuộc loại này, khi giao của chúng liên thông đường và chứa điểm gốc. Với hình số tám, định lý cho nhóm tự do trên hai phần tử sinh, $\mathbb{Z} \ast \mathbb{Z}$.

Hàm `Pushout` của gói `finlim` đánh số các phần tử của $B$ là $0, \dots, |B| - 1$ và đánh số các phần tử của $C$ tiếp theo sau chúng. Nó hợp các lớp của $f(a)$ và $|B| + g(a)$ với mỗi $a \in A$. Phép thử `TestPushout` dán hai tập hai điểm tại một điểm, và tìm được ba điểm, tức tổng nêm của hai tập hữu hạn. Nó cũng dán các điểm $0$ và $2$ của $\{0, 1, 2\}$ vào một tập một điểm, tìm được hai lớp, và kiểm tra rằng đối giới hạn tổng quát của @sec:lim-general cho cùng con số đó trên span này.

::: check chk:lim-pullbacks
1. Cho $f, g \colon \mathbb{Z} \to \mathbb{Z}/3$ đều là phép rút gọn mod $3$. Hãy mô tả $\mathbb{Z} \times_{\mathbb{Z}/3} \mathbb{Z}$ như một tập con của $\mathbb{Z}^2$.
2. Tính $|X \times_Z Y|$ với $X = \{0, \dots, 5\}$, $Y = \{0, \dots, 3\}$, $Z = \{0, 1, 2\}$ và $f$, $g$ là phép lấy số dư mod $3$.
3. Tìm đối tích thớ trong $\mathsf{Set}$ của hai phép bao hàm của $\{1\}$ vào $\{1, 2\}$ và vào $\{1, 3\}$.
:::
