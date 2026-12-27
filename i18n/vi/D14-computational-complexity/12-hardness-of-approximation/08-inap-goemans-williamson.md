---
title: "Làm tròn các vectơ"
source: content/D14-computational-complexity/12-hardness-of-approximation/08-inap-goemans-williamson.md
source_hash: "85b77eb4"
translator: agent
reviewed_by: ""
---

Với MAX-CUT, đạt một nửa số cạnh thì dễ. Goemans và Williamson tìm ra tỉ số $0.878$ bằng một ý tưởng mới: giải một bài toán với các vectơ thay cho các dấu, rồi trở lại các dấu nhờ một mặt phẳng ngẫu nhiên [@goemanswilliamson1995].

## Từ dấu tới vectơ

Cho $G$ là một đồ thị với các đỉnh $1, \dots, n$ và các trọng số hữu tỉ $w_{ij} \geq 0$ trên các cạnh. Cho mỗi đỉnh một dấu $x_i \in \{1, -1\}$. Cạnh $ij$ bị cắt nếu $x_i x_j = -1$, nên trọng số của lát cắt là $\sum_{ij} w_{ij} \frac{1 - x_i x_j}{2}$. Bây giờ ta cho phép dùng các vectơ đơn vị $v_i \in \mathbb{R}^n$ thay cho các dấu:
$$
\text{cực đại hóa } \sum_{ij \in E} w_{ij} \frac{1 - \langle v_i, v_j \rangle}{2} \quad \text{với ràng buộc } \|v_i\| = 1 \text{ với mọi } i .
$$ {#eq:inap-vector-program}
Gọi $\mathrm{sdp}(G)$ là giá trị lớn nhất. Các dấu là trường hợp mà mọi vectơ đều là $v$ hoặc $-v$. Vậy $\mathrm{sdp}(G) \geq \mathrm{maxcut}(G)$. Một bài toán mở rộng như vậy được gọi là một bài toán nới lỏng.

Ma trận $X$ với các phần tử $X_{ij} = \langle v_i, v_j \rangle$ là [[positive-semidefinite|nửa xác định dương]] và có các phần tử trên đường chéo bằng $1$. Mỗi ma trận như vậy xuất phát từ $n$ vectơ đơn vị. Giá trị là một hàm tuyến tính của $X$. Một bài toán quy hoạch nửa xác định cực đại hóa một hàm tuyến tính của một ma trận đối xứng, trong đó ma trận này nửa xác định dương và thỏa mãn hữu hạn phương trình tuyến tính. Vậy @eq:inap-vector-program là một bài toán như thế. Ta phát biểu kết quả tiếp theo về việc giải bài toán này mà không chứng minh.

*Độ chính xác.* Có một thuật toán với tính chất sau. Với một số hữu tỉ $\eta \in (0, 1)$, thuật toán tìm được một ma trận hữu tỉ đối xứng $X'$ có các phần tử trên đường chéo bằng $1$ sao cho $X' + \eta I$ nửa xác định dương, và
$$
\sum_{ij \in E} w_{ij} \frac{1 - X'_{ij}}{2} \geq \mathrm{sdp}(G) - \eta\, w(E), \qquad w(E) = \sum_{ij \in E} w_{ij} .
$$ {#eq:inap-accuracy}
Thời gian của thuật toán là đa thức theo độ dài của đầu vào và theo $\log(1/\eta)$. Kết quả này suy ra từ phương pháp ellipsoid [@grotschellovaszschrijver1981]. Đòi hỏi một nghiệm chính xác là quá nhiều, vì các phần tử của nghiệm đó có thể là số vô tỉ.

## Mặt phẳng ngẫu nhiên

::: theorem thm:inap-goemans-williamson (Goemans và Williamson) {lean="none: việc giải các bài toán quy hoạch nửa xác định chưa có trong Mathlib"}
Theo kết quả @eq:inap-accuracy về các bài toán quy hoạch nửa xác định, khẳng định sau đúng. Đặt
$$
\alpha = \min_{0 < \theta \leq \pi} \frac{2}{\pi} \cdot \frac{\theta}{1 - \cos \theta} = 0.878567\dots
$$
Với mỗi số hữu tỉ $\varepsilon \in (0, \frac12)$, có một thuật toán với các bit ngẫu nhiên và thời gian đa thức tìm được, cho mỗi đồ thị $G$ với các trọng số hữu tỉ $w_{ij} \geq 0$, một lát cắt có trọng số trung bình ít nhất là $(\alpha - \varepsilon)\, \mathrm{maxcut}(G)$. Hơn nữa, $\mathrm{maxcut}(G) \geq \alpha\, \mathrm{sdp}(G)$.
:::

Đây là [[goemans-williamson-algorithm|**thuật toán Goemans-Williamson**]]. Ý tưởng của chứng minh như sau: một mặt phẳng ngẫu nhiên qua gốc tọa độ tách hai vectơ với xác suất bằng góc giữa hai vectơ đó chia cho $\pi$ (@fig:inap-plane). Với mỗi góc, ta so sánh xác suất này với phần đóng góp của cạnh vào bài toán quy hoạch.

::: figure fig:inap-plane {fig=d14-inap-plane width=0.75}
Hai vectơ đơn vị với góc $\theta$, được nhìn trong mặt phẳng của chính chúng. Mặt phẳng ngẫu nhiên hiện ra như một đường thẳng. Mặt phẳng này tách hai vectơ nếu đường thẳng đó nằm trong hai hình quạt được tô, mỗi hình quạt có góc $\theta$.
:::

::: proof
*Các vectơ.* Giả sử $w(E) > 0$, vì trong trường hợp còn lại lát cắt nào cũng tốt nhất. Lấy $X'$ từ @eq:inap-accuracy với $\eta = \varepsilon/4$, và đặt $X = (X' + 2\eta I)/(1 + 2\eta)$. Ma trận $X' + \eta I$ nửa xác định dương, nên $X$ xác định dương. Các phần tử trên đường chéo của $X$ bằng $1$. Giá trị của $X$ là
$$
\sum_{ij \in E} \frac{w_{ij}}{2} \Bigl( 1 - \frac{X'_{ij}}{1 + 2\eta} \Bigr) \geq \frac{1}{1 + 2\eta} \sum_{ij \in E} w_{ij} \frac{1 - X'_{ij}}{2} \geq (1 - 2\eta) \bigl( \mathrm{sdp}(G) - \eta\, w(E) \bigr) .
$$
Một lát cắt ngẫu nhiên trung bình có một nửa tổng trọng số, như trong @thm:drnd-max-cut, nên $w(E) \leq 2\, \mathrm{maxcut}(G) \leq 2\, \mathrm{sdp}(G)$. Do đó giá trị này ít nhất là $(1 - 2\eta)^2\, \mathrm{sdp}(G) \geq (1 - 4\eta)\, \mathrm{sdp}(G) = (1 - \varepsilon)\, \mathrm{sdp}(G)$. Viết $X = V^{\mathsf{T}} V$ bằng thuật toán Cholesky (@alg:cholesky). Các cột của $V$ là các vectơ đơn vị $v_1, \dots, v_n$ với $\langle v_i, v_j \rangle = X_{ij}$.

*Mặt phẳng.* Chọn một vectơ $r \in \mathbb{R}^n$ có các phần tử độc lập với phân phối chuẩn tắc. Đỉnh $i$ vào phía thứ nhất nếu $\langle v_i, r \rangle \geq 0$, và vào phía thứ hai nếu không. Mật độ của $r$ là $(2\pi)^{-n/2} e^{-\|r\|^2/2}$. Mật độ này chỉ phụ thuộc vào độ dài của $r$, nên nó như nhau trong mọi cơ sở trực chuẩn.

*Một cạnh.* Gọi $\theta \in [0, \pi]$ là góc giữa $v_i$ và $v_j$. Nếu $\theta = 0$, thì cạnh không bao giờ bị cắt. Nếu $\theta = \pi$, thì cạnh bị cắt trừ khi $\langle v_i, r \rangle = 0$, và trường hợp này có xác suất $0$. Trong các trường hợp còn lại, lấy một cơ sở trực chuẩn mà hai vectơ đầu tiên sinh ra mặt phẳng của $v_i$ và $v_j$. Hai tọa độ đầu của $r$ trong cơ sở này là một điểm của mặt phẳng đó, và hướng của điểm này có phân phối đều trên đường tròn. Dấu của hai tích trong khác nhau khi và chỉ khi đường thẳng vuông góc với hướng này tách $v_i$ khỏi $v_j$ (@fig:inap-plane). Các hướng như vậy là hai cung có độ dài $\theta$, nên
$$
\Pr[\text{cạnh } ij \text{ bị cắt}] = \frac{2\theta}{2\pi} = \frac{\theta}{\pi} .
$$

*So sánh.* Theo cách chọn $\alpha$, ta có $\frac{\theta}{\pi} \geq \alpha \frac{1 - \cos\theta}{2}$ với $0 < \theta \leq \pi$. Với $\theta = 0$, cả hai vế đều bằng $0$. Nhân với $w_{ij} \geq 0$ rồi cộng lại. Trọng số trung bình của lát cắt ít nhất là
$$
\alpha \sum_{ij \in E} w_{ij} \frac{1 - \langle v_i, v_j \rangle}{2} \geq \alpha (1 - \varepsilon)\, \mathrm{sdp}(G) \geq (\alpha - \varepsilon)\, \mathrm{maxcut}(G) .
$$
Lát cắt lớn nhất ít nhất bằng trung bình, nên $\mathrm{maxcut}(G) \geq \alpha(1 - \varepsilon)\, \mathrm{sdp}(G)$ với mỗi $\varepsilon$, và do đó $\mathrm{maxcut}(G) \geq \alpha\, \mathrm{sdp}(G)$.

*Hằng số.* Thương $q(\theta) = \frac{2}{\pi} \frac{\theta}{1 - \cos\theta}$ dần tới $\infty$ khi $\theta \to 0$, và $q(\pi) = 1$. Đạo hàm của $q$ bằng $0$ nếu $1 - \cos\theta = \theta \sin\theta$, và với $0 < \theta < \pi$ điều này có nghĩa là $\tan\frac{\theta}{2} = \theta$. Hàm $\tan\frac\theta2 - \theta$ lồi ngặt trên $[0, \pi)$. Hàm này bằng $0$ tại $\theta = 0$, có hệ số góc $-\frac12$ tại đó, và dần tới $\infty$. Vậy hàm này có đúng một không điểm $\theta_0 > 0$. Đó là $\theta_0 = 2.33112\dots$, tức là $133.56$ độ. Tại đó $q(\theta_0) = \frac{2}{\pi \sin\theta_0} = 0.878567\dots < 1$, và đây là giá trị nhỏ nhất (@fig:inap-constant).

*Các số hữu hạn chữ số.* Một chương trình chỉ tính các vectơ $v_i$ và $r$ với hữu hạn chữ số. Một dấu chỉ có thể bị sai khi $|\langle v_i, r \rangle|$ nhiều nhất bằng sai số $\tau$ của số tính được. Số $\langle v_i, r \rangle$ là một biến chuẩn tắc, nên xác suất này nhiều nhất là $\tau$. Với $\tau = \varepsilon/n$ và các cận tương tự cho các chữ số của $r$, mọi dấu đều đúng với xác suất ít nhất là $1 - 2\varepsilon$. Vì $w(E) \leq 2\,\mathrm{maxcut}(G)$, trung bình giảm nhiều nhất $4\varepsilon\, \mathrm{maxcut}(G)$. Hãy bắt đầu với $\varepsilon/5$ thay cho $\varepsilon$.
:::

::: figure fig:inap-constant {fig=d14-inap-constant width=0.9}
Xác suất để một cạnh bị cắt, chia cho phần đóng góp của cạnh vào bài toán quy hoạch, là một hàm của góc. Giá trị nhỏ nhất $0.878567\dots$ đạt được tại $133.56$ độ. Giá trị tại $144$ độ ứng với chu trình có năm đỉnh.
:::

Chính xác hơn, $\alpha = 0.8785672\dots$, nên $\alpha > 0.878567$.

*Từ trung bình tới một lần chạy.* Gọi $Z$ là trọng số của lát cắt chia cho $\mathrm{maxcut}(G)$. Khi đó $Z \leq 1$ và $\mathbb{E}[Z] \geq \alpha - \varepsilon$. Gọi $p$ là xác suất của $Z \geq \alpha - 2\varepsilon$. Nếu $\alpha \leq 2\varepsilon$, thì $p = 1$. Trong trường hợp còn lại, ta được $\alpha - \varepsilon \leq p + \alpha - 2\varepsilon$, nên $p \geq \varepsilon$. Cho $s \geq 1$. Lấy lát cắt tốt nhất trong $\lceil s/\varepsilon \rceil$ lần chạy độc lập. Lát cắt này đạt ít nhất phần $\alpha - 2\varepsilon$ của trọng số lớn nhất với xác suất ít nhất là $1 - (1 - \varepsilon)^{s/\varepsilon} \geq 1 - e^{-s}$.

## Năm đỉnh

::: example ex:inap-five-cycle (Chu trình có năm đỉnh)
Lấy chu trình có năm đỉnh với mọi trọng số bằng $1$. Số cạnh bị cắt trong một chu trình là số chẵn, nên lát cắt lớn nhất có $4$ cạnh. Đặt $v_1, \dots, v_5$ vào một mặt phẳng sao cho hai đỉnh kề có góc $\frac{4\pi}{5}$, tức là $144$ độ. Giá trị là $5 \cdot \frac{1 - \cos(4\pi/5)}{2} = 4.5225$.

Không có cách chọn nào tốt hơn. Gọi $L$ là ma trận có dạng toàn phương $\sum_{ij \in E} (x_i - x_j)^2$. Trị riêng lớn nhất của $L$ là $2 - 2\cos\frac{4\pi}{5} = 3.6180$. Áp dụng điều này cho mỗi tọa độ của các vectơ:
$$
\sum_{ij \in E} \frac{1 - \langle v_i, v_j \rangle}{2} = \frac14 \sum_{ij \in E} \|v_i - v_j\|^2 \leq \frac{3.6180\dots}{4} \sum_{i=1}^{5} \|v_i\|^2 = 4.5225\dots
$$
Vậy $\mathrm{maxcut}/\mathrm{sdp} = 4/4.5225 = 0.88446$, gần với $\alpha$. Mỗi cạnh bị cắt với xác suất $\frac45$. Trung bình là $4$, và không lát cắt nào có nhiều cạnh hơn, nên với đúng các vectơ này, mỗi mặt phẳng ngẫu nhiên cho một lát cắt tốt nhất, với xác suất một.
:::

Với một bài toán cực đại hóa, [[integrality-gap|**khe nguyên**]] của một bài toán nới lỏng là cận dưới lớn nhất, trên mọi thể hiện có giá trị tối ưu dương, của giá trị tối ưu chia cho giá trị tối ưu của bài toán nới lỏng. Với một bài toán cực tiểu hóa, khe nguyên là cận trên nhỏ nhất của thương này. Với @eq:inap-vector-program, định lý chỉ ra rằng khe nguyên ít nhất là $\alpha$. Chu trình trên chỉ ra rằng khe nguyên nhiều nhất là $0.88446$. Một thuật toán chỉ so sánh lát cắt của mình với $\mathrm{sdp}(G)$ không thể chứng minh một tỉ số lớn hơn con số này.

Nếu các trọng số có thể mang cả hai dấu, thì phép so sánh cho mỗi cạnh không còn đúng. Với các tổng $\sum_{i,j} a_{ij} \langle u_i, v_j \rangle$, trong đó $a_{ij}$ là các số thực tùy ý, bất đẳng thức Grothendieck so sánh giá trị tốt nhất với các vectơ đơn vị và giá trị tốt nhất với các dấu, sai khác một hằng số. P8 chứng minh bất đẳng thức này.

Một chương trình nhỏ không cần phương pháp ellipsoid. Hàm `Vectors` bắt đầu với các vectơ đơn vị ngẫu nhiên. Nếu mọi vectơ khác đều cố định, thì $v_i$ tốt nhất có hướng ngược với $\sum_j w_{ij} v_j$. Hàm này xử lý lần lượt các đỉnh, `rounds` lượt. Giá trị không bao giờ giảm, nhưng cuốn sách này không đưa ra bảo đảm nào cho cách cải thiện dần đó. Kiểu `Graph` có số đỉnh `N` và danh sách `Edges` gồm các cạnh với hai đầu mút `U`, `V` và trọng số `W`. Hàm phụ `Direction` trả về một vectơ đơn vị ngẫu nhiên, và `dot` là tích trong. Hàm `Round` cắt bằng mặt phẳng có vectơ pháp tuyến là `normal`.

```go file=examples/D14/approx/maxcut.go region=vectors
// Vectors starts with one random unit vector for each vertex and improves the value of the program
// for MAX-CUT. A step replaces the vector of one vertex by the best one for the other vectors.
func (g Graph) Vectors(dim, rounds int, rng *rand.Rand) [][]float64 {
    x := make([][]float64, g.N)
    for v := range x {
        x[v] = Direction(dim, rng)
    }
    for range rounds {
        for v := range x {
            pull := make([]float64, dim) // the weighted sum of the vectors of the neighbours
            for _, e := range g.Edges {
                if e.U != v && e.V != v {
                    continue
                }
                for i, c := range x[e.U+e.V-v] {
                    pull[i] += e.W * c
                }
            }
            if length := math.Sqrt(dot(pull, pull)); length > 1e-12 {
                for i, c := range pull {
                    x[v][i] = -c / length
                }
            }
        }
    }
    return x
}

// Round cuts the vectors with a plane. The vertices on its positive side get the value true.
func Round(x [][]float64, normal []float64) []bool {
    side := make([]bool, len(x))
    for v := range x {
        side[v] = dot(x[v], normal) >= 0
    }
    return side
}
```

::: check chk:inap-goemans-williamson
1. Những vectơ nào là nghiệm của @eq:inap-vector-program đối với một đồ thị hai phía? Mặt phẳng ngẫu nhiên làm gì với các vectơ đó?
2. Với một tam giác, góc giữa hai vectơ bất kỳ là $120$ độ. Tính giá trị của bài toán quy hoạch, lát cắt lớn nhất và trung bình của thuật toán.
3. Vì sao chứng minh cần $w_{ij} \geq 0$? Nêu tên bước đó.
:::
