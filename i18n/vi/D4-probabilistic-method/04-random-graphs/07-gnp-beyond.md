---
title: Vượt qua các ngưỡng đầu tiên
source: content/D4-probabilistic-method/04-random-graphs/07-gnp-beyond.md
source_hash: "c6c2ba2a"
translator: agent
reviewed_by: ""
---

Trên một tập đỉnh đếm được, đồ thị ngẫu nhiên hầu chắc chắn là một đồ thị cố định. Mục này chứng minh sự kiện đó, rồi phát biểu các ngưỡng của cặp ghép hoàn hảo và chu trình Hamilton.

## Đồ thị ngẫu nhiên đếm được

Cho $0 < p < 1$. Liệt kê các cặp của $\mathbb{N} = \{0, 1, 2, \dots\}$ thành $e_1, e_2, \dots$. Các phân phối $\nu_n$ của $n$ biến Bernoulli độc lập với trung bình $p$ tương thích với nhau, nên @thm:indep-kolmogorov-extension cho các biến độc lập $X_1, X_2, \dots$ với các phân phối này. Đồ thị $G(\mathbb{N}, p)$ có cạnh $e_k$ khi $X_k = 1$.

::: definition def:gnp-rado (Tính chất mở rộng và đồ thị Rado)
Một đồ thị đếm được $R$ có *tính chất mở rộng* khi điều sau đúng. Với mọi hai tập đỉnh hữu hạn rời nhau $U$ và $W$, tồn tại một đỉnh $z \notin U \cup W$ kề với mọi đỉnh của $U$ và không kề với đỉnh nào của $W$. Một **đồ thị Rado** là một đồ thị đếm được có tính chất mở rộng.
:::

::: lean def:gnp-rado
:::

Định nghĩa này không rỗng: @ex:gnp-bit cho một đồ thị Rado, và @prop:gnp-rado chỉ ra rằng một đồ thị ngẫu nhiên đếm được là đồ thị Rado với xác suất 1.

::: proposition prop:gnp-rado (Đồ thị ngẫu nhiên đếm được) {lean="none: needs `G(ℕ, p)` as a measure and a back-and-forth isomorphism; the proof is long"}
Cho $0 < p < 1$.

1. Với xác suất 1, $G(\mathbb{N}, p)$ có tính chất mở rộng.
2. Hai đồ thị Rado bất kỳ đều đẳng cấu với nhau.

Vậy với xác suất 1, $G(\mathbb{N}, p)$ [[graph-isomorphism|đẳng cấu]] với một đồ thị cố định, với mọi $p$.
:::

::: proof
1. Cố định hai tập hữu hạn rời nhau $U$ và $W$ có $a$ và $b$ đỉnh. Với mỗi $z \notin U \cup W$, gọi $A_z$ là biến cố $z$ kề với mọi đỉnh của $U$ và không kề với đỉnh nào của $W$. Khi đó $\mathbb{P}(A_z) = p^a (1 - p)^b > 0$. Các biến cố $A_z$ với các $z$ khác nhau phụ thuộc vào các tập cặp rời nhau, nên chúng độc lập toàn phần. Tổng các xác suất của chúng là vô hạn, nên theo @thm:borel-cantelli-second, với xác suất 1 có vô hạn biến cố trong số đó xảy ra, và do đó có ít nhất một biến cố xảy ra. Số cặp $(U, W)$ là đếm được, và một hợp đếm được của các biến cố có xác suất 0 có xác suất 0. Vậy với xác suất 1, tính chất đúng cho mọi cặp cùng một lúc.

2. Cho $G$ và $H$ là các đồ thị Rado với các đỉnh $g_0, g_1, \dots$ và $h_0, h_1, \dots$. Ta dựng các song ánh $f_k$ từ các tập đỉnh hữu hạn của $G$ lên các tập đỉnh hữu hạn của $H$, mỗi song ánh mở rộng song ánh trước đó. Mỗi $f_k$ thỏa mãn: $x$ và $y$ kề nhau trong $G$ khi và chỉ khi $f_k(x)$ và $f_k(y)$ kề nhau trong $H$. Bắt đầu với ánh xạ rỗng. Ở một bước chẵn, gọi $g$ là đỉnh đầu tiên của $G$ nằm ngoài miền xác định của $f_k$. Gọi $U$ là tập ảnh của các đỉnh trong miền xác định kề với $g$, và $W$ là tập ảnh của các đỉnh còn lại. Tính chất mở rộng của $H$ cho $z \notin U \cup W$, nên $z$ nằm ngoài tập ảnh, và $f_{k + 1} = f_k \cup \{(g, z)\}$ bảo toàn quan hệ kề. Ở một bước lẻ, làm tương tự từ $H$ sang $G$ với ánh xạ ngược. Đây là phương pháp tiến lùi. Mọi $g_i$ đều vào miền xác định và mọi $h_i$ đều vào tập ảnh, nên hợp của các ánh xạ là một đẳng cấu.
:::

Một đồ thị Rado chứa mọi đồ thị hữu hạn dưới dạng đồ thị con cảm sinh: ta thêm lần lượt từng đỉnh, mỗi đỉnh nhờ tính chất mở rộng (@exr:gnp-rado-universal).

::: example ex:gnp-bit (Đồ thị các chữ số nhị phân)
Lấy các đỉnh $0, 1, 2, \dots$, và với $i < j$, nối $i$ với $j$ khi chữ số nhị phân của $j$ ở hàng $2^i$ bằng 1. Cho $U$ và $W$ là hai tập hữu hạn rời nhau, và cho $M$ lớn hơn mọi phần tử của $U \cup W$. Đặt
$$ z = 2^M + \sum_{u \in U} 2^u . $$
Khi đó $z \ge 2^M > M$, nên $z \notin U \cup W$, và mỗi $x \in U \cup W$ đều nhỏ hơn $z$. Chữ số của $z$ ở hàng $2^x$ bằng 1 với $x \in U$ và bằng 0 với $x \in W$. Vậy $z$ kề với mọi đỉnh của $U$ và không kề với đỉnh nào của $W$, và đồ thị này là một đồ thị Rado. Trong @fig:gnp-rado, các tập $U = \{0, 1\}$ và $W = \{2\}$ có nhân chứng $z = 3$, là nhân chứng nhỏ nhất, vì $3$ có các chữ số 1, 1 và 0 ở các hàng 1, 2 và 4.
:::

::: figure fig:gnp-rado {fig=d4-gnp-rado width=1}
Tính chất mở rộng. (a) Với hai tập hữu hạn rời nhau $U$ và $W$, một đỉnh $z$ nằm ngoài cả hai tập kề với mọi đỉnh của $U$ và không kề với đỉnh nào của $W$. (b) Đồ thị các chữ số nhị phân trên các đỉnh từ 0 đến 7, với 12 cạnh. Với $U = \{0, 1\}$ và $W = \{2\}$, nhân chứng nhỏ nhất là $z = 3$.
:::

## Cặp ghép hoàn hảo và chu trình Hamilton

Một [[perfect-matching|cặp ghép hoàn hảo]] đòi hỏi không có đỉnh cô lập, và một [[hamiltonian-cycle|chu trình Hamilton]] đòi hỏi mọi bậc đều ít nhất là 2. Với cả hai tính chất, vật cản địa phương này là vật cản cuối cùng.

::: proposition prop:gnp-hamilton (Cặp ghép và chu trình Hamilton, phát biểu không chứng minh) {lean="none: a cited result, stated without proof in the book"}
Cho $c$ là một hằng số thực.

1. Cho $n$ chẵn và $p = (\ln n + c)/n$. Khi đó $\mathbb{P}(G(n, p) \text{ có một cặp ghép hoàn hảo}) \to e^{-e^{-c}}$.
2. Cho $p = (\ln n + \ln \ln n + c)/n$. Khi đó $\mathbb{P}(G(n, p) \text{ có một chu trình Hamilton}) \to e^{-e^{-c}}$.
:::

Phần 1 thuộc về Erdős và Rényi [@erdosrenyi1966], và phần 2 thuộc về Komlós và Szemerédi [@komlosszemeredi1983]. Trong cả hai phần, giới hạn chính là giới hạn của xác suất để bậc nhỏ nhất ít nhất là 1, hoặc ít nhất là 2. Với phần 2, số trung bình các đỉnh bậc 1 là
$$ n (n - 1) p (1 - p)^{n - 2} = (1 + o(1)) \, n \ln n \, e^{-\ln n - \ln \ln n - c} \to e^{-c} , $$
và số đỉnh cô lập có trung bình dần tới 0. Vậy ngưỡng dịch đi $\ln \ln n / n$ so với ngưỡng của tính liên thông.

Các chứng minh dùng các phép quay của Pósa [@posa1976]. Lấy một đường đi dài nhất $P = v_0 v_1 \dots v_k$. Nếu $v_k$ kề với $v_i$ với $i < k - 1$, thì $v_0 \dots v_i v_k v_{k - 1} \dots v_{i + 1}$ là một đường đi dài nhất khác với đầu mút mới $v_{i + 1}$. Trong một đồ thị ngẫu nhiên, các phép quay cho nhiều đầu mút, và có một cặp đầu mút là cạnh khép kín một chu trình. D18 Đồ thị ngẫu nhiên trình bày chứng minh đầy đủ.

::: check chk:gnp-beyond
1. Vì sao các biến cố $A_z$ trong chứng minh của @prop:gnp-rado độc lập toàn phần?
2. Trong đồ thị của @ex:gnp-bit, hãy tìm nhân chứng của $U = \{1\}$ và $W = \{0, 2\}$ mà chứng minh cho với $M = 3$, và nhân chứng nhỏ nhất.
3. Tại $p = (\ln n + c)/n$, giới hạn của xác suất có một chu trình Hamilton là bao nhiêu?
:::
