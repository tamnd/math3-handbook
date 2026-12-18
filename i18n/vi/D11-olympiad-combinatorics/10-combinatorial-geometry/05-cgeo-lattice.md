---
title: Điểm lưới
source: content/D11-olympiad-combinatorics/10-combinatorial-geometry/05-cgeo-lattice.md
source_hash: "8d52f123"
translator: agent
reviewed_by: ""
---

Một điểm lưới là một điểm của mặt phẳng có tọa độ nguyên. Một đa giác lưới là một đa giác có các đỉnh là điểm lưới. Với một đa giác lưới, ta viết $I$ cho số điểm lưới bên trong nó và $B$ cho số điểm lưới trên biên của nó. Các đỉnh được tính trong $B$, và các điểm lưới nằm bên trong các cạnh cũng vậy.

## Các điểm trên một đoạn thẳng

::: lemma lem:cgeo-segment (Điểm lưới trên một đoạn thẳng)
Cho $P$ và $Q$ là các điểm lưới với $Q - P = (a, b) \ne (0, 0)$, và cho $d = \gcd(a, b)$. Khi đó đoạn thẳng $PQ$ chứa đúng $d + 1$ điểm lưới, và chúng cắt nó thành $d$ phần bằng nhau.
:::

::: proof
Dời $P$ về gốc tọa độ. Viết $a = d a'$ và $b = d b'$, nên $\gcd(a', b') = 1$. $d + 1$ điểm $k (a', b')$ với $k = 0, 1, \dots, d$ là các điểm lưới trên đoạn thẳng, cách đều nhau. Ngược lại, cho $t (a, b)$ với $0 \le t \le 1$ là một điểm lưới, nên $ta$ và $tb$ là các số nguyên. Theo [[greatest-common-divisor|đẳng thức Bézout]], có các số nguyên $u$, $v$ với $u a' + v b' = 1$. Khi đó $td = u (t a) + v (t b)$ là một số nguyên, nên $t = k/d$ với một số nguyên $k$ thỏa $0 \le k \le d$.
:::

Vậy các điểm lưới trên biên của một đa giác lưới đến từ các cạnh: một cạnh có vectơ $(a, b)$ góp thêm $\gcd(a, b)$ điểm, gồm đầu mút xa của nó và các điểm bên trong nó.

## Định lý Pick

::: theorem thm:cgeo-pick (Định lý Pick)
Diện tích của mọi đa giác lưới là

$$
I + \frac{B}{2} - 1.
$$ {#eq:cgeo-pick}
:::

@fig:cgeo-pick cho thấy công thức trên một đa giác có 9 đỉnh và bước của chứng minh cho các tam giác. Định lý xuất hiện năm 1899 [@pick1899]. Chứng minh chỉ ra rằng diện tích và công thức thay đổi theo cùng một cách khi ta cắt một đa giác làm hai, rồi kiểm tra chúng trên các mảnh nhỏ.

::: figure fig:cgeo-pick {fig=d11-cgeo-pick}
Trái: một đa giác lưới có 9 đỉnh. Nó chứa $I = 19$ điểm lưới bên trong, các chấm đặc, và $B = 16$ điểm trên biên, các chấm rỗng, và diện tích của nó là $19 + 8 - 1 = 26$. Phải: tam giác có các đỉnh $(0, 0)$, $(5, 2)$ và $(2, 4)$ là hình chữ nhật $5 \times 4$ trừ đi ba tam giác vuông, được tô đậm. Diện tích của nó là $20 - 5 - 4 - 3 = 8 = 7 + 2 - 1$.
:::

::: proof
Viết $f(P) = I + B/2 - 1$ cho một đa giác lưới $P$. Chứng minh gồm bốn bước.

*Bước 1: $f$ có tính cộng.* Cho một đoạn thẳng nối hai điểm lưới trên biên của $P$ cắt $P$ thành hai đa giác lưới $P_1$ và $P_2$, và cho đoạn thẳng chứa $k$ điểm lưới. Hai đầu mút của nó nằm trên biên của $P$, và $k - 2$ điểm lưới còn lại của nó nằm bên trong $P$ nhưng trên biên của $P_1$ và $P_2$. Vậy

$$
I = I_1 + I_2 + (k - 2), \qquad B = B_1 + B_2 - 2k + 2,
$$

vì $k$ điểm của đoạn thẳng được đếm trong cả $B_1$ và $B_2$, và chỉ có hai đầu mút thuộc $B$. Khi đó $f(P) = I_1 + I_2 + \frac{B_1 + B_2}{2} - 2 = f(P_1) + f(P_2)$. Diện tích cũng cộng lại theo cùng cách đó. Vậy nếu hai trong số $P$, $P_1$, $P_2$ thỏa mãn công thức Pick, thì đa giác thứ ba cũng vậy.

*Bước 2: hình chữ nhật.* Cho $R$ là một hình chữ nhật có các cạnh $a$ và $b$ nằm dọc theo các đường lưới. Khi đó $I = (a - 1)(b - 1)$ và $B = 2a + 2b$, nên $f(R) = ab$, chính là diện tích.

*Bước 3: tam giác.* Một đường chéo của hình chữ nhật $R$ cắt nó thành hai tam giác vuông có các cạnh góc vuông $a$ và $b$. Phép quay nửa vòng quanh tâm của $R$ biến lưới thành chính nó và đổi chỗ hai tam giác, nên chúng có cùng giá trị $f$. Theo Bước 1, mỗi tam giác có $f = ab/2$, chính là diện tích của nó. Một tam giác lưới tổng quát $T$ nằm trong hình chữ nhật nhỏ nhất có các cạnh trên các đường lưới chứa nó. Trong trường hợp thông thường của @fig:cgeo-pick, hình chữ nhật là $T$ cùng với ba tam giác vuông loại này, ghép dọc theo các cạnh của $T$. Bước 1 áp dụng ba lần cho công thức Pick với $T$. Các trường hợp khác, khi $T$ có một cạnh nằm dọc theo một đường lưới hoặc hình chữ nhật cần thêm một hình chữ nhật nhỏ, làm theo cùng cách đó (@exr:cgeo-pick-cases).

*Bước 4: đa giác.* Tam giác phân $P$ theo @thm:cgeo-triangulation. Các tam giác là tam giác lưới, vì các đỉnh của chúng là các đỉnh của $P$. Ta dùng quy nạp theo số tam giác. Nếu có hai tam giác trở lên, một đường chéo của phép tam giác phân cắt $P$ thành hai đa giác lưới đã được tam giác phân có ít tam giác hơn, và Bước 1 hoàn tất bước quy nạp.
:::

::: corollary cor:cgeo-empty (Tam giác lưới rỗng)
Một tam giác lưới không có điểm lưới nào ngoài các đỉnh của nó, ở bên trong hay trên các cạnh, có diện tích $1/2$.
:::

::: proof
Ở đây $I = 0$ và $B = 3$, và @eq:cgeo-pick cho $0 + 3/2 - 1 = 1/2$.
:::

Định lý Pick không mở rộng được lên ba chiều. Năm 1957, Reeve tìm ra các tứ diện lưới không có điểm lưới nào ngoài các đỉnh của chúng và có thể tích lớn tùy ý [@reeve1957]; @exr:cgeo-reeve yêu cầu tìm chúng.

## Các điểm nhìn thấy được

Đứng tại gốc tọa độ của một vườn cây có một cây tại mỗi điểm lưới khác. Một cây tại $(a, b)$ là nhìn thấy được khi không có cây nào khác đứng trên đoạn thẳng mở từ gốc tọa độ đến $(a, b)$.

::: proposition prop:cgeo-visible (Điểm lưới nhìn thấy được)
Một điểm lưới $(a, b) \ne (0, 0)$ nhìn thấy được từ gốc tọa độ đúng khi $\gcd(a, b) = 1$.
:::

::: proof
Theo @lem:cgeo-segment, đoạn thẳng từ gốc tọa độ đến $(a, b)$ chứa $\gcd(a, b) + 1$ điểm lưới. Hai đầu mút của nó là hai trong số đó, nên đoạn thẳng mở chứa $\gcd(a, b) - 1$ cây. Số này bằng không đúng khi $\gcd(a, b) = 1$.
:::

::: lean prop:cgeo-visible
:::

::: example ex:cgeo-hidden-block (Một khối bị che)
Với mọi $n \ge 1$, có một khối $n \times n$ các điểm lưới, không điểm nào trong số đó nhìn thấy được từ gốc tọa độ.

Ta muốn các số nguyên $a, b > 0$ sao cho $\gcd(a + i, b + j) > 1$ với mọi $i, j$ trong $\{0, 1, \dots, n - 1\}$. Lấy $n^2$ số nguyên tố khác nhau $p_{ij}$, mỗi số ứng với một cặp $(i, j)$. Theo [[chinese-remainder-theorem|định lý phần dư Trung Hoa]], có một $a > 0$ với $a \equiv -i \pmod{p_{ij}}$ với mọi cặp, vì các mô-đun nguyên tố cùng nhau. Tương tự, có một $b > 0$ với $b \equiv -j \pmod{p_{ij}}$ với mọi cặp. Khi đó $p_{ij}$ chia hết cả $a + i$ lẫn $b + j$, và theo @prop:cgeo-visible, điểm $(a + i, b + j)$ bị che. Với $n = 2$, các số nguyên tố $p_{00} = 2$, $p_{01} = 7$, $p_{10} = 5$ và $p_{11} = 3$ cho $a = 14$ và $b = 20$, và khối gồm $(14, 20)$, $(14, 21)$, $(15, 20)$, $(15, 21)$ bị che.
:::

Các điểm nhìn thấy được không hiếm: @exr:cgeo-visible-count đếm chúng trong một hình vuông nhỏ, và khoảng $6/\pi^2$, tức 61 phần trăm, các điểm trong một hình vuông lớn là nhìn thấy được.

::: check chk:cgeo-lattice
1. Tam giác có các đỉnh $(0, 0)$, $(4, 0)$ và $(0, 6)$ có bao nhiêu điểm lưới trên biên và bao nhiêu điểm bên trong?
2. Điểm $(12, 18)$ có nhìn thấy được từ gốc tọa độ không? Đoạn thẳng từ gốc tọa độ đến nó chứa bao nhiêu điểm lưới?
3. Hình vuông có các đỉnh $(0, 0)$, $(1, 2)$, $(-1, 3)$ và $(-2, 1)$ có diện tích bao nhiêu, và $B$ và $I$ bằng bao nhiêu?
4. Trong Bước 1 của chứng minh của @thm:cgeo-pick, vì sao số đếm $I$ tăng thêm $k - 2$ chứ không phải $k$?
:::
