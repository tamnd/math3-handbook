---
title: "Lực lượng của beta N"
source: content/G27-dimension-and-continua/03-stone-cech-compactification/05-stch-beta-n-size.md
source_hash: "b55af56e"
translator: agent
reviewed_by: ""
---

Mục này chứng minh rằng $\beta \mathbb{N}$ có $2^{\mathfrak{c}}$ điểm, cận dưới mà G1 đã để lại không chứng minh trong @prop:tych-beta-n-size. Công cụ là một họ lớn các tập con của một tập đếm được, ở vị trí tổng quát.

## Các họ độc lập

::: definition def:stch-independent (Họ độc lập) {lean="none: not yet tied to Mathlib; the tie waits for Math3/G27/Ch03StoneCech.lean"}
Cho $S$ là một tập vô hạn. Một họ $\mathcal{X}$ các tập con của $S$ là độc lập khi với các phần tử đôi một khác nhau $X_1, \dots, X_n, Y_1, \dots, Y_m \in \mathcal{X}$, tập
$$ X_1 \cap \dots \cap X_n \cap (S \setminus Y_1) \cap \dots \cap (S \setminus Y_m) $$
là vô hạn. Với một tập hữu hạn $S$, ta chỉ đòi hỏi các tập này khác rỗng.
:::

Trong $\mathbb{N}$, các tập $\{ n : \text{chữ số nhị phân thứ } k \text{ của } n \text{ là } 1 \}$, $k \in \mathbb{N}$, tạo thành một họ độc lập đếm được. Ta cần một họ độc lập có $\mathfrak{c}$ phần tử.

Cho $P$ là tập các cặp $(F, \mathcal{A})$, trong đó $F$ là một tập con hữu hạn của $\mathbb{N}$ và $\mathcal{A}$ là một họ các tập con của $F$. Chỉ có đếm được tập $F$, và với mỗi $F$ chỉ có hữu hạn họ $\mathcal{A}$, nên $P$ là vô hạn đếm được. Với $A \subseteq \mathbb{N}$, đặt
$$ X_A = \{ (F, \mathcal{A}) \in P : A \cap F \in \mathcal{A} \} . $$
Một cặp chỉ nhìn $A$ qua cửa sổ $F$, và $\mathcal{A}$ liệt kê những hình ảnh qua cửa sổ mà cặp đó chấp nhận (@fig:stch-independent).

::: figure fig:stch-independent {fig=g27-stch-independent width=0.9}
Các tập $A = \{0\}$, $B = \{1\}$ và $C = \{0, 1\}$ có các vết $a = \{0\}$, $b = \{1\}$ và $c = \{0, 1\}$ trên $F = \{0, 1\}$. Mỗi cột là một cặp $(F, \mathcal{A})$, với $\mathcal{A}$ được viết ở dưới cùng. Một chấm đặc nghĩa là cặp đó thuộc $X_A$, $X_B$ hoặc $X_C$. Tám cột cho đủ cả tám mẫu.
:::

::: theorem thm:stch-beta-n-size (Lực lượng của $\beta \mathbb{N}$) {lean="none: Mathlib has StoneCech; this count is not yet tied; the tie waits for Math3/G27/Ch03StoneCech.lean"}
1. Các tập $X_A$, $A \subseteq \mathbb{N}$, tạo thành một họ độc lập các tập con của $P$, và $X_A \ne X_B$ khi $A \ne B$. Vậy có một họ độc lập gồm $\mathfrak{c}$ tập con của $\mathbb{N}$.
2. Có đúng $2^{\mathfrak{c}}$ siêu lọc tự do trên $\mathbb{N}$. Vậy $\lvert \mathbb{N}^* \rvert = \lvert \beta \mathbb{N} \rvert = 2^{\mathfrak{c}}$, với mỗi compact hóa Stone-Čech của $\mathbb{N}$.
3. Tập $\mathbb{N}^*$ đóng trong $\beta \mathbb{N}$ và không có điểm cô lập. Mỗi tập mở khác rỗng của $\mathbb{N}^*$ có $2^{\mathfrak{c}}$ điểm.
:::

::: proof
1. Cho $A_1, \dots, A_n, B_1, \dots, B_m$ là các tập con đôi một khác nhau của $\mathbb{N}$. Với mỗi cặp tập trong số đó, chọn một số trong hiệu đối xứng của chúng, và cho $F_0$ là tập các số đã chọn. Với mỗi tập hữu hạn $F \supseteq F_0$, các vết $A_i \cap F$ và $B_j \cap F$ đôi một khác nhau. Đặt $\mathcal{A} = \{ A_1 \cap F, \dots, A_n \cap F \}$. Khi đó $(F, \mathcal{A})$ thuộc mỗi tập $X_{A_i}$ và không thuộc tập $X_{B_j}$ nào. Có vô hạn tập hữu hạn $F \supseteq F_0$, nên tổ hợp Boole là vô hạn. Với $n = m = 1$, điều này cho $X_A \ne X_B$. Họ này có $\lvert \mathcal{P}(\mathbb{N}) \rvert = \mathfrak{c}$ phần tử (@prop:crd-continuum), và một song ánh từ $P$ lên $\mathbb{N}$ chuyển họ này sang $\mathbb{N}$.

2. Ta làm việc trên $P$ thay cho $\mathbb{N}$. Với mỗi ánh xạ $\varphi \colon \mathcal{P}(\mathbb{N}) \to \{ 0, 1 \}$, cho $\mathcal{S}_\varphi$ gồm các tập $X_A$ với $\varphi(A) = 1$, các tập $P \setminus X_A$ với $\varphi(A) = 0$, và các tập con đối hữu hạn của $P$. Một giao hữu hạn của các phần tử của $\mathcal{S}_\varphi$ chứa một tổ hợp Boole của các tập $X_A$ đôi một khác nhau bớt đi một tập hữu hạn, nên theo phần 1, giao đó khác rỗng. Theo @thm:club-ultrafilter-exists, bộ lọc sinh bởi $\mathcal{S}_\varphi$ nằm trong một siêu lọc $u_\varphi$, và siêu lọc này là tự do. Nếu $\varphi(A) = 1$ và $\psi(A) = 0$ thì $X_A \in u_\varphi$ và $P \setminus X_A \in u_\psi$, nên $u_\varphi \ne u_\psi$. Vậy có ít nhất $2^{\mathfrak{c}}$ siêu lọc tự do.

Một siêu lọc là một tập con của $\mathcal{P}(\mathbb{N})$, nên có nhiều nhất $2^{\mathfrak{c}}$ siêu lọc. Theo định lý Schröder-Bernstein, có đúng $2^{\mathfrak{c}}$ siêu lọc tự do, và chúng là các điểm của $\mathbb{N}^*$ (@thm:tych-beta-n). Ngoài ra $\lvert \beta \mathbb{N} \rvert = \aleph_0 + 2^{\mathfrak{c}} = 2^{\mathfrak{c}}$, và hai compact hóa Stone-Čech thì đồng phôi với nhau (@thm:tych-stone-cech).

3. Mỗi điểm $n$ là tập mở $\hat{\{n\}}$, nên $\mathbb{N}^*$ đóng. Một tập mở khác rỗng của $\mathbb{N}^*$ chứa một tập khác rỗng $\hat{A} \cap \mathbb{N}^*$, và $A$ vô hạn, vì một siêu lọc tự do không chứa tập hữu hạn nào. Cho $j \colon \mathbb{N} \to A$ là một song ánh. Với một siêu lọc tự do $u$, họ $\{ B \subseteq \mathbb{N} : j^{-1}(B \cap A) \in u \}$ là một siêu lọc tự do chứa $A$, và các siêu lọc $u$ khác nhau cho các họ khác nhau. Theo phần 2, có $2^{\mathfrak{c}}$ họ như vậy. Vậy mỗi tập mở khác rỗng của $\mathbb{N}^*$ có nhiều hơn một điểm, và $\mathbb{N}^*$ không có điểm cô lập.
:::

Chương trình trong examples/G27/independent kiểm tra các trường hợp đầu tiên của phần 1. $8$ tập $X_A$ với $A \subseteq \{0, 1, 2\}$ cho đủ cả $256$ mẫu trên $318$ cặp với $F \subseteq \{0, 1, 2\}$ (@exr:stch-patterns-compute).

Định lý vẫn đúng khi thay $\mathbb{N}$ bằng một tập vô hạn bất kỳ (@exr:stch-independent-kappa): một tập có lực lượng $\kappa$ có $2^{2^\kappa}$ siêu lọc. Pospíšil đã chứng minh số đếm này vào năm 1937 [@pospisil1937].

::: check chk:stch-beta-n-size
1. Vì sao họ $\{ \{ n : \text{chữ số nhị phân thứ } k \text{ của } n \text{ là } 1 \} : k \in \mathbb{N} \}$ là độc lập?
2. Cho $A = \{0\}$ và $B = \{1\}$. Tìm một cặp thuộc $X_A \cap X_B$ và một cặp thuộc $X_A \setminus X_B$.
3. Vì sao các siêu lọc $u_\varphi$ trong chứng minh phải chứa các tập đối hữu hạn, nếu ta muốn chúng là các điểm của $\mathbb{N}^*$?
:::
