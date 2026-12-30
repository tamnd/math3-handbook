---
title: "Độ hoạt động của các cơ sở"
source: content/D13-posets-lattices-matroids/11-tutte-polynomial/06-ttp-activities.md
source_hash: "2d8ef8af"
translator: agent
reviewed_by: ""
---

@prop:ttp-counts nói rằng $T(M; 1, 1)$ đếm các cơ sở. Mục này chỉ ra rằng chính $T(M)$ là một tổng theo các cơ sở, mỗi cơ sở cho một đơn thức $x^i y^j$. Các số $i$ và $j$ phụ thuộc vào một thứ tự của các phần tử, nhưng tổng thì không. Đây là định nghĩa đầu tiên của Tutte cho đa thức này, với đồ thị [@tutte1954b].

## Các phần tử hoạt động

Cố định một thứ tự toàn phần $<$ trên $E$, như trong @sec:glt-broken-circuits. Với một tập $A$ và $e \in E$, ta viết $A_{>e}$ cho tập các phần tử của $A$ lớn hơn $e$, và $A_{<e}$ cho tập các phần tử nhỏ hơn $e$. Cho $B$ là một cơ sở. Với $f \notin B$, tập $C(f, B)$ là [[fundamental-circuit|mạch cơ bản]] của @prop:mtd-fundamental. Với $e \in B$, tập $C^{*}(e, B)$ là đối mạch cơ bản: mạch cơ bản của $e$ ứng với cơ sở $E \setminus B$ của $M^{*}$. Nó giao với $B$ chỉ tại $e$.

::: definition def:ttp-activity (Các phần tử hoạt động) {lean="none: Mathlib has `Matroid.fundCircuit` and `Matroid.fundCocircuit` but no activities; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Cho $B$ là một cơ sở của $M$. Một phần tử $e \in B$ là *hoạt động trong* nếu $e$ là phần tử nhỏ nhất của $C^{*}(e, B)$. Một phần tử $f \notin B$ là *hoạt động ngoài* nếu $f$ là phần tử nhỏ nhất của $C(f, B)$. Ta viết $\operatorname{In}(B)$ và $\operatorname{Ex}(B)$ cho các tập gồm các phần tử này, và gọi $\lvert \operatorname{In}(B) \rvert$ và $\lvert \operatorname{Ex}(B) \rvert$ lần lượt là độ hoạt động trong và độ hoạt động ngoài của $B$. Hai số này cùng nhau là **độ hoạt động của cơ sở** $B$.
:::

Với một cây khung $B$ của một đa đồ thị liên thông, $C(f, B)$ là chu trình mà $f$ khép kín trong $B$. Tập $C^{*}(e, B)$ là tập các cạnh nối hai phần của tập đỉnh do $B \setminus \{e\}$ tách ra. @fig:ttp-activities cho thấy cả hai với một cây khung của $K_4$.

::: figure fig:ttp-activities {fig=d13-ttp-activities width=0.9}
Cây khung $B = \{13, 14, 23\}$ của $K_4$ (nét đậm), với thứ tự $12 < 13 < 14 < 23 < 24 < 34$. Bên trái: cạnh $12$ khép kín chu trình $\{12, 13, 23\}$ và là cạnh nhỏ nhất của chu trình đó, nên $12$ là hoạt động ngoài. Các cạnh $24$ và $34$ khép kín các chu trình có cạnh nhỏ nhất là $13$. Bên phải: bỏ $14$ thì đỉnh $4$ bị tách ra, và lát cắt $\{14, 24, 34\}$ có cạnh nhỏ nhất là $14$, nên $14$ là hoạt động trong. Các lát cắt của $13$ và $23$ chứa $12$.
:::

::: theorem thm:ttp-activities (Khai triển theo độ hoạt động) {lean="none: Mathlib has no Tutte polynomial and no activities; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Với mọi matroid $M$ và mọi thứ tự toàn phần trên các phần tử của nó, ta có
$$ T(M; x, y) = \sum_{B \text{ là cơ sở}} x^{\lvert \operatorname{In}(B) \rvert} \, y^{\lvert \operatorname{Ex}(B) \rvert} . $$
:::

Chứng minh chia các tập con của $E$ thành các khối, mỗi cơ sở một khối. Khối của $B$ là *đoạn* gồm mọi tập $A$ với $B \setminus \operatorname{In}(B) \subseteq A \subseteq B \cup \operatorname{Ex}(B)$. @fig:ttp-intervals cho thấy ba khối của một tam giác. Ta cần hai sự kiện về bao đóng. Thứ nhất, nếu $e \in \operatorname{cl}(X)$, thì $X \cup \{e\} \subseteq \operatorname{cl}(X)$, nên $\operatorname{cl}(X \cup \{e\}) = \operatorname{cl}(X)$ theo @thm:mtd-closure. Thứ hai, nếu $\operatorname{cl}(X) = \operatorname{cl}(Y)$, thì $\operatorname{cl}(X \cup \{e\}) = \operatorname{cl}(Y \cup \{e\})$: thật vậy, $X \cup \{e\} \subseteq \operatorname{cl}(Y) \cup \{e\} \subseteq \operatorname{cl}(Y \cup \{e\})$, @thm:mtd-closure cho một bao hàm thức, và bao hàm thức kia có được do tính đối xứng. Ta cũng dùng mô tả bao đóng bằng các mạch từ @sec:mtd-closure: với $e \notin X$, ta có $e \in \operatorname{cl}(X)$ khi và chỉ khi có một mạch $C$ với $e \in C \subseteq X \cup \{e\}$.

::: figure fig:ttp-intervals {fig=d13-ttp-intervals width=0.85}
Tám tập con của tập các cạnh $a < b < c$ của một tam giác, được chia thành ba đoạn. Cơ sở $ab$ có $\operatorname{In} = \{a, b\}$ và $\operatorname{Ex} = \emptyset$, và đoạn của nó chứa $\emptyset$, $a$, $b$ và $ab$. Cơ sở $ac$ có $\operatorname{In} = \{a\}$, và đoạn của nó chứa $c$ và $ac$. Cơ sở $bc$ có $\operatorname{Ex} = \{a\}$, và đoạn của nó chứa $bc$ và $abc$. Các hạng tử là $x^2$, $x$ và $y$.
:::

::: proof
Ta viết $\operatorname{In}$ và $\operatorname{Ex}$ cho $\operatorname{In}(B)$ và $\operatorname{Ex}(B)$ khi $B$ đã rõ. Trước hết là một nhận xét. Cho $u \in \operatorname{In}$ và $f \in \operatorname{Ex}$. Khi đó $u \notin C(f, B)$. Thật vậy, giả sử $u \in C(f, B)$. Khi đó $f \in C^{*}(u, B)$ theo @lem:mdm-fundamental-pair, nên $u < f$, vì $u$ nhỏ nhất trong $C^{*}(u, B)$, và $f < u$, vì $f$ nhỏ nhất trong $C(f, B)$.

Bước 1: tổng trên một đoạn. Cho $I \subseteq \operatorname{In}$, cho $X \subseteq \operatorname{Ex}$, và đặt $A = (B \setminus I) \cup X$. Với $f \in X$, nhận xét cho $C(f, B) \setminus \{f\} \subseteq B \setminus I$, nên $f \in \operatorname{cl}(B \setminus I)$. Thêm lần lượt từng phần tử của $X$, sự kiện thứ nhất về bao đóng cho $\operatorname{cl}(A) = \operatorname{cl}(B \setminus I)$. Một tập và bao đóng của nó có cùng hạng, và $B \setminus I$ độc lập. Vậy $r(A) = r(E) - \lvert I \rvert$ và $\lvert A \rvert - r(A) = \lvert X \rvert$. Tổng các hạng tử của các tập này trong @eq:ttp-tutte là
$$ \sum_{I \subseteq \operatorname{In}} \sum_{X \subseteq \operatorname{Ex}} (x - 1)^{\lvert I \rvert} (y - 1)^{\lvert X \rvert} = x^{\lvert \operatorname{In} \rvert} \, y^{\lvert \operatorname{Ex} \rvert} , $$
theo định lý nhị thức.

Bước 2: mỗi tập $A \subseteq E$ nằm trong nhiều nhất một đoạn. Với $A$, ta đặt
$$ J = \{ a \in A : a \notin \operatorname{cl}(A_{>a}) \} , \qquad L = \{ w \in E \setminus A : w \notin \operatorname{cl}(A \cup (E \setminus A)_{<w}) \} . $$
Cho $A$ nằm trong đoạn của $B$. Ta chứng minh $A \cap B = J$ và $B \setminus A = L$. Khi đó $B = J \cup L$ được xác định bởi $A$. Trong mỗi trường hợp dưới đây, $H$ là siêu phẳng $E \setminus C^{*}(u, B)$ của phần 3 của @prop:mdm-cocircuits, ứng với phần tử $u \in B$ đang xét. Nó là một phẳng không chứa $u$, nên một tập nằm trong $H$ có bao đóng nằm trong $H$.

- Cho $a \in A \setminus B$. Khi đó $a \in \operatorname{Ex}$, và các phần tử của $C(a, B) \setminus \{a\}$ thuộc $B$ và lớn hơn $a$. Theo nhận xét, không phần tử nào trong số đó thuộc $B \setminus A \subseteq \operatorname{In}$. Vậy $C(a, B) \setminus \{a\} \subseteq A_{>a}$, mô tả bằng mạch cho $a \in \operatorname{cl}(A_{>a})$, và $a \notin J$.
- Cho $u \in A \cap B$, và giả sử có $z \in A_{>u} \cap C^{*}(u, B)$. Khi đó $z \notin B$, nên $z \in \operatorname{Ex}$. Theo @lem:mdm-fundamental-pair, $u \in C(z, B)$, nên $z < u$, điều này sai. Vậy $A_{>u} \subseteq H$, $u \notin \operatorname{cl}(A_{>u})$, và $u \in J$.
- Cho $u \in B \setminus A$, nên $u \in \operatorname{In}$. Giả sử có $z \in C^{*}(u, B)$ nằm trong $A \cup (E \setminus A)_{<u}$. Khi đó $z \ne u$, nên $z \notin B$ và $u < z$. Nếu $z \in A$, thì $z \in \operatorname{Ex}$, và nhận xét không cho phép điều đó. Vậy $z \notin A$ và $z < u$, điều này sai. Vậy $A \cup (E \setminus A)_{<u} \subseteq H$, và $u \in L$.
- Cho $w \notin A \cup B$. Cho $u \in C(w, B) \cap (B \setminus A)$. Khi đó $u \in \operatorname{In}$, và $w \in C^{*}(u, B)$ theo @lem:mdm-fundamental-pair, nên $u < w$. Vậy $C(w, B) \setminus \{w\} \subseteq A \cup (E \setminus A)_{<w}$, mô tả bằng mạch đặt $w$ vào bao đóng của tập này, và $w \notin L$.

Bước 3: mỗi tập $A$ nằm trong một đoạn. Lấy $J$ và $L$ như trong Bước 2. Với mọi $e \in E$, ta chứng minh $\operatorname{cl}(A_{>e}) = \operatorname{cl}(J_{>e})$ bằng quy nạp theo $\lvert A_{>e} \rvert$. Nếu $A_{>e} = \emptyset$, thì không có gì để chứng minh. Trong trường hợp còn lại, cho $a$ là phần tử nhỏ nhất của $A_{>e}$. Khi đó $A_{>e} = A_{>a} \cup \{a\}$, và theo giả thiết quy nạp, $\operatorname{cl}(A_{>a}) = \operatorname{cl}(J_{>a})$. Nếu $a \in J$, sự kiện thứ hai về bao đóng cho khẳng định. Nếu $a \notin J$, thì $a \in \operatorname{cl}(J_{>a})$, và sự kiện thứ nhất cho $\operatorname{cl}(A_{>e}) = \operatorname{cl}(A_{>a}) = \operatorname{cl}(J_{>a}) = \operatorname{cl}(J_{>e})$. Cùng lập luận đó cho $\operatorname{cl}(A) = \operatorname{cl}(J)$, và sau đó, bằng quy nạp theo $\lvert (E \setminus A)_{<z} \rvert$, cho $\operatorname{cl}(A \cup (E \setminus A)_{<z}) = \operatorname{cl}(J \cup L_{<z})$ với mọi $z$. Khi đã thêm toàn bộ $E \setminus A$, điều này cho $\operatorname{cl}(J \cup L) = \operatorname{cl}(E) = E$.

Vậy mỗi $a \in J$ nằm ngoài $\operatorname{cl}(J_{>a})$, và mỗi $w \in L$ nằm ngoài $\operatorname{cl}(J \cup L_{<w})$. Thêm vào một tập độc lập $S$ một phần tử nằm ngoài $\operatorname{cl}(S)$ thì hạng tăng thêm $1$, nên tập mới vẫn độc lập. Thêm các phần tử của $J$ từ lớn nhất trở xuống, rồi thêm các phần tử của $L$ từ nhỏ nhất trở lên. Vậy $B = J \cup L$ độc lập, và nó sinh ra $E$, nên nó là một cơ sở. Còn phải chứng minh $L \subseteq \operatorname{In}(B)$ và $A \setminus J \subseteq \operatorname{Ex}(B)$. Khi đó $B \setminus \operatorname{In}(B) \subseteq J \subseteq A \subseteq B \cup \operatorname{Ex}(B)$.

- Cho $f \in A \setminus J$. Khi đó $f \notin B$ và $f \in \operatorname{cl}(J_{>f})$. Vậy có một mạch $C$ với $f \in C \subseteq J_{>f} \cup \{f\} \subseteq B \cup \{f\}$. Vậy $C = C(f, B)$ theo @prop:mtd-fundamental, và $f$ là phần tử nhỏ nhất của nó.
- Cho $u \in L$, và giả sử có $z \in C^{*}(u, B)$ với $z < u$. Khi đó $z \notin B$, và $u \in C(z, B)$ theo @lem:mdm-fundamental-pair. Nếu $z \in A$, thì theo trường hợp thứ nhất, $C(z, B) \subseteq J \cup \{z\}$, điều này sai vì $u \in L$. Nếu $z \notin A$, thì $z \notin L$, nên $z \in \operatorname{cl}(J \cup L_{<z})$, và như trong trường hợp thứ nhất, $C(z, B) \subseteq J \cup L_{<z} \cup \{z\}$. Khi đó $u < z$, điều này sai. Vậy $u$ nhỏ nhất trong $C^{*}(u, B)$.

Theo Bước 2 và Bước 3, các đoạn chia các tập con của $E$ thành các phần rời nhau. Lấy tổng của Bước 1 theo các cơ sở, ta được định lý.
:::

::: corollary cor:ttp-coefficients (Các hệ số đếm cơ sở) {lean="none: Mathlib has no Tutte polynomial and no activities; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Cho $T(M; x, y) = \sum_{i, j} t_{ij} x^i y^j$. Với mọi thứ tự toàn phần trên $E$, số cơ sở $B$ có $\lvert \operatorname{In}(B) \rvert = i$ và $\lvert \operatorname{Ex}(B) \rvert = j$ bằng $t_{ij}$. Vậy số này không phụ thuộc vào thứ tự.
:::

::: proof
So sánh các hệ số của $x^i y^j$ trong @def:ttp-tutte và trong @thm:ttp-activities.
:::

Tutte định nghĩa đa thức của ông cho các đồ thị liên thông bằng tổng của @thm:ttp-activities, với cạnh lớn nhất của mỗi chu trình và mỗi lát cắt thay cho cạnh nhỏ nhất. Ông chứng minh rằng tổng không phụ thuộc vào thứ tự, và gọi đó là “có vẻ là một kết quả mới về cây khung” [@tutte1954b]. Đảo ngược thứ tự thì luật của ông trở thành luật của ta. Dưới đây là khai triển cho $K_4$ với thứ tự $12 < 13 < 14 < 23 < 24 < 34$. Chương trình của @sec:ttp-recursion tính khai triển này, và kiểm tra @thm:ttp-activities và các đoạn trên mọi matroid có nhiều nhất năm phần tử, với các thứ tự ngẫu nhiên.

| Cây | In | Ex | Hạng tử | Cây | In | Ex | Hạng tử |
|---|---|---|---|---|---|---|---|
| 12, 13, 14 | 12, 13, 14 | không có | $x^3$ | 12, 24, 34 | 12 | 23 | $xy$ |
| 12, 13, 24 | 12, 13 | không có | $x^2$ | 13, 14, 23 | 14 | 12 | $xy$ |
| 12, 13, 34 | 12, 13 | không có | $x^2$ | 13, 14, 24 | 13 | 12 | $xy$ |
| 12, 14, 23 | 12, 14 | không có | $x^2$ | 13, 23, 24 | không có | 12 | $y$ |
| 12, 14, 34 | 12 | 13 | $xy$ | 13, 23, 34 | không có | 12 | $y$ |
| 12, 23, 24 | 12 | không có | $x$ | 13, 24, 34 | không có | 12, 23 | $y^2$ |
| 12, 23, 34 | 12 | không có | $x$ | 14, 23, 24 | không có | 12, 13 | $y^2$ |
| 14, 24, 34 | không có | 12, 13, 23 | $y^3$ | 14, 23, 34 | không có | 12, 13 | $y^2$ |

Các cột In và Ex liệt kê các cạnh hoạt động trong và các cạnh hoạt động ngoài. Tổng các hạng tử là $x^3 + 3x^2 + 2x + 4xy + 2y + 3y^2 + y^3$, chính là đa thức của @fig:ttp-grid.

::: check chk:ttp-activities

1. Tìm $\operatorname{In}(B)$ và $\operatorname{Ex}(B)$ của mỗi cơ sở $B$ của tam giác với thứ tự $c < b < a$, và kiểm tra rằng tổng các hạng tử là $x^2 + x + y$.
2. Cho $e$ là phần tử nhỏ nhất của một tập $E$ khác rỗng. Chỉ ra rằng $e \in \operatorname{In}(B) \cup \operatorname{Ex}(B)$ với mọi cơ sở $B$. Điều này cho biết gì về hạng tử tự do của $T(M)$?
3. Trong bảng của $K_4$, kiểm tra hàng của cây $\{12, 24, 34\}$ bằng cách tìm các chu trình và các lát cắt.
:::
