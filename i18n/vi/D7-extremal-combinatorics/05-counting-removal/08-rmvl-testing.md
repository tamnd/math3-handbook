---
title: "Phép kiểm tra với ít câu hỏi"
source: content/D7-extremal-combinatorics/05-counting-removal/08-rmvl-testing.md
source_hash: "65530d4e"
translator: agent
reviewed_by: ""
---

Một mạng có một tỉ đỉnh, và ta muốn biết nó có chứa tam giác hay không. Để chắc chắn, ta phải xem một phần lớn của mạng. Nhưng giả sử một câu trả lời yếu hơn là đủ: mạng không có tam giác, hay nó ở *xa* tính chất không có tam giác? Khi đó chỉ cần một số lượng cố định các đỉnh ngẫu nhiên, và số này không phụ thuộc vào kích thước của mạng.

::: definition def:rmvl-far (Ở xa một tính chất)
Một *tính chất* của đồ thị là một tập $\mathcal{P}$ gồm các đồ thị sao cho nếu một đồ thị thuộc $\mathcal{P}$ thì mọi đồ thị đẳng cấu với nó cũng thuộc $\mathcal{P}$. Cho $\varepsilon > 0$. Một đồ thị $G$ trên $n$ đỉnh là *$\varepsilon$-xa* $\mathcal{P}$ nếu không đồ thị nào thuộc $\mathcal{P}$ trên cùng tập đỉnh có khoảng cách chỉnh sửa không quá $\varepsilon n^2$ đến $G$.
:::

Bài toán **kiểm tra tính chất** đòi hỏi một thuật toán ngẫu nhiên chỉ xem ít đỉnh của $G$ mà phân biệt được các đồ thị thuộc $\mathcal{P}$ với các đồ thị $\varepsilon$-xa $\mathcal{P}$. Với các đồ thị ở giữa, câu trả lời nào cũng được chấp nhận. Phép kiểm tra xem $q$ đỉnh ngẫu nhiên và mọi cặp trong số đó, trong đó $q$ phụ thuộc vào $\varepsilon$ nhưng không phụ thuộc vào $n$. Nó phải cho câu trả lời đúng với xác suất ít nhất $\frac{2}{3}$. Nếu nó chấp nhận mọi đồ thị thuộc $\mathcal{P}$ với xác suất 1 thì nó có *sai lầm một phía*. Nếu không, nó có *sai lầm hai phía*.

::: algorithm alg:rmvl-tester (Phép kiểm tra cho đồ thị không có tam giác)
Đầu vào: một đồ thị $G$ có $n \ge 1$ đỉnh và một số nguyên $q \ge 3$.

1. chọn các đỉnh $v_1, \dots, v_q$ của $G$ một cách độc lập và với phân phối đều
2. với mọi $i < j < k$: nếu $v_i v_j$, $v_j v_k$ và $v_i v_k$ là các cạnh, trả về “bác bỏ”
3. trả về “chấp nhận”
:::

::: theorem thm:rmvl-tester (Phép kiểm tra là đúng)
Với mỗi $\varepsilon > 0$ có một số $q$ sao cho @alg:rmvl-tester có hai tính chất sau với mọi đồ thị $G$.

1. Nếu $G$ không có tam giác thì phép kiểm tra chấp nhận.
2. Nếu $G$ là $\varepsilon$-xa tính chất không có tam giác thì phép kiểm tra bác bỏ với xác suất ít nhất $\frac{2}{3}$.
:::

::: proof
Phần thứ nhất là rõ ràng, vì phép kiểm tra chỉ bác bỏ khi nó thấy một tam giác.

Gọi $\delta$ là số mà @thm:rmvl-triangle-removal cho với $\varepsilon$, đặt $s = \lceil \frac{1}{5 \delta} \rceil$ và $q = 3s$. Cho $G$ có $n$ đỉnh và là $\varepsilon$-xa tính chất không có tam giác. Khi đó mọi cách xóa không quá $\varepsilon n^2$ cạnh đều không làm cho $G$ hết tam giác, nên $G$ có nhiều hơn $\delta n^3$ tam giác. Ba đỉnh ngẫu nhiên độc lập tạo thành một tam giác với xác suất lớn hơn $\frac{6 \delta n^3}{n^3} = 6 \delta$, vì mỗi tam giác có 6 thứ tự. Chia $q$ đỉnh thành $s$ nhóm, mỗi nhóm ba đỉnh. Các nhóm độc lập với nhau. Vậy xác suất để không nhóm nào là một tam giác không quá $(1 - 6 \delta)^s \le e^{-6 \delta s} \le e^{-6/5} < \frac{1}{3}$.
:::

Phần khó không phải là phép kiểm tra. Phần khó là sự kiện sau: một đồ thị cần xóa nhiều cạnh thì có nhiều tam giác.

::: example ex:rmvl-test (Một đồ thị 3-phần đầy đủ)
Cho $G$ là đồ thị 3-phần đầy đủ có các lớp $A$, $B$, $C$ với kích thước $a \le b \le c$. Nó không còn tam giác nếu ta xóa cả $ab$ cạnh giữa $A$ và $B$. Xóa ít cạnh hơn thì không đủ. Đánh số các đỉnh của mỗi lớp từ 0, và lấy các tam giác có các số $i$, $j$ và $(i + j) \bmod c$ với $i < a$ và $j < b$. Ta được $ab$ tam giác đôi một không có cạnh chung.

Cho $a = 0.1 n$ và $b = c = 0.45 n$. Khi đó $ab = 0.045 n^2$, nên $G$ là $\varepsilon$-xa tính chất không có tam giác với mỗi $\varepsilon < 0.045$. Ba đỉnh ngẫu nhiên tạo thành một tam giác với xác suất $6 \cdot 0.1 \cdot 0.45^2 = 0.1215$. Với 9 nhóm ba đỉnh, cận của chứng minh cho $1 - 0.8785^9 \ge 0.68$, nên ở đây $q = 27$ là đủ. Phép kiểm tra xem mọi bộ ba của mẫu, và nó thấy một tam giác nếu mẫu giao với cả ba lớp. Điều này xảy ra với xác suất
$$ 1 - 0.9^q - 2 \cdot 0.55^q + 0.1^q + 2 \cdot 0.45^q . $$
Với $q = 11$, xác suất này đã lớn hơn $\frac{2}{3}$. @fig:rmvl-tester so sánh hai con số.
:::

::: figure fig:rmvl-tester {fig=d7-rmvl-tester width=0.72}
Xác suất để phép kiểm tra bác bỏ đồ thị của @ex:rmvl-test, theo số $q$ đỉnh được lấy mẫu. Các điểm tô đặc: phép kiểm tra xem mọi bộ ba của mẫu. Các điểm rỗng: nó chỉ xem $\frac{q}{3}$ nhóm ba đỉnh, như trong chứng minh. Đường nét đứt ở mức $\frac{2}{3}$.
:::

## Các phép kiểm tra hai phía

Một số tính chất có thể kiểm tra được, nhưng không thể với sai lầm một phía. Số cạnh là ví dụ đầu tiên. Một mẫu cho thấy số cạnh với sai số nhỏ.

::: proposition prop:rmvl-sample (Mật độ của một mẫu)
Cho $G$ là một đồ thị có $n \ge 1$ đỉnh và $m$ cạnh. Chọn $v_1, \dots, v_q$ một cách độc lập và với phân phối đều, với $q \ge 2$. Gọi $X$ là tỉ lệ các cặp mà $v_i v_j$ là một cạnh trong số $\binom{q}{2}$ cặp $i < j$. Khi đó với mỗi $\eta > 0$ ta có
$$ \mathbb{P}\left( \left\lvert X - \frac{2m}{n^2} \right\rvert \ge \eta \right) \le 2 e^{-q \eta^2 / 2} . $$
:::

::: proof
Với $i < j$, cặp $(v_i, v_j)$ là một trong $n^2$ cặp, và $2m$ cặp trong số đó là các cạnh. Vậy $\mathbb{E} X = \frac{2m}{n^2}$. Nếu ta thay đổi một $v_i$ thì chỉ $q - 1$ cặp có $i$ có thể thay đổi, nên $X$ thay đổi không quá $\frac{q-1}{\binom{q}{2}} = \frac{2}{q}$. Tổng các bình phương của các cận này là $q \cdot \frac{4}{q^2} = \frac{4}{q}$. Bất đẳng thức hiệu bị chặn (@thm:expo-bounded-differences) cho $\mathbb{P}(X - \mathbb{E}X \ge \eta) \le e^{-2 \eta^2 q / 4}$, và cho cùng cận đó với phía kia.
:::

Với $\eta = \frac{1}{10}$ và $q = 359$, vế phải nhỏ hơn $\frac{1}{3}$. Vậy 359 đỉnh là đủ để biết mật độ với sai số không quá $0.1$ với xác suất $\frac{2}{3}$, cho mỗi đồ thị có kích thước bất kỳ. @exr:rmvl-edge-test xây dựng một phép kiểm tra từ điều này.

## Các kết quả được phát biểu

Bốn định lý sau đi xa hơn theo cùng hướng này. Ta phát biểu chúng mà không chứng minh, và không chứng minh nào trong cuốn sách này dùng đến chúng.

1. *Xóa bỏ với bản sao cảm sinh.* Với mỗi đồ thị $H$ có $h$ đỉnh và mỗi $\varepsilon > 0$ có một $\delta > 0$ với tính chất sau. Với một đồ thị trên $n$ đỉnh có không quá $\delta n^h$ bản sao cảm sinh của $H$, có thể thay đổi không quá $\varepsilon n^2$ cặp đỉnh sao cho không còn bản sao cảm sinh nào. Alon, Fischer, Krivelevich và Szegedy đã chứng minh điều này năm 2000 [@alonfischer2000]. Ở đây ta còn phải thêm cạnh, và không thể xóa hết cạnh của một cặp phần không chính quy mà không thận trọng.
2. *Các tính chất di truyền.* Một tính chất là di truyền nếu khi một đồ thị có tính chất đó thì mọi đồ thị con cảm sinh của nó cũng vậy. Ví dụ là các đồ thị hai phía, các đồ thị hoàn hảo, và các đồ thị không chứa $H$ cảm sinh. N. Alon và A. Shapira đã chứng minh rằng mỗi tính chất di truyền đều có thể kiểm tra được với sai lầm một phía [@alonshapira2008]. Phép kiểm tra lấy một tập ngẫu nhiên gồm $q$ đỉnh và chấp nhận nếu đồ thị con cảm sinh có tính chất đó.
3. *Một cận tốt hơn.* Trong bổ đề xóa bỏ đồ thị cho một đồ thị $H$, có thể lấy $\frac{1}{\delta}$ là một tháp các số 2 với $\varepsilon \le \frac{1}{2}$. Chiều cao của tháp không quá $C \log \frac{1}{\varepsilon}$, trong đó $C$ phụ thuộc vào $H$. Đây là định lý của J. Fox [@fox2011]. Chứng minh bằng bổ đề chính quy chỉ cho một chiều cao là một lũy thừa của $\frac{1}{\varepsilon}$.
4. *Siêu đồ thị.* Cho $\mathcal{H}$ là một siêu đồ thị $k$-đều có $h$ đỉnh và ít nhất một cạnh, và cho $\varepsilon > 0$. Có một $\delta > 0$ với tính chất sau. Một siêu đồ thị $k$-đều trên $n$ đỉnh có không quá $\delta n^h$ bản sao của $\mathcal{H}$ trở thành không chứa $\mathcal{H}$ sau khi xóa không quá $\varepsilon n^k$ cạnh. W. T. Gowers [@gowers2007] cùng B. Nagle, V. Rödl và M. Schacht [@naglerodlschacht2006] đã chứng minh điều này bằng các bổ đề chính quy cho siêu đồ thị. Từ đó ta có định lý Szemerédi, theo cùng cách mà @thm:rmvl-triangle-removal cho định lý Roth.

::: pitfall pit:rmvl-far-close (Không ở xa không có nghĩa là không có tam giác)
Một đồ thị có đúng một tam giác không phải là đồ thị không có tam giác. Nhưng nếu $n$ lớn thì phép kiểm tra gần như luôn chấp nhận nó. Đây không phải là sai lầm của phép kiểm tra. Đồ thị này không $\varepsilon$-xa tính chất không có tam giác, nên phép kiểm tra không có nghĩa vụ gì ở đó.
:::

::: check chk:rmvl-testing
1. Một đồ thị trên $n$ đỉnh có $n$ tam giác đôi một không có cạnh chung và không có tam giác nào khác. Với những $\varepsilon$ nào thì nó là $\varepsilon$-xa tính chất không có tam giác? Phép kiểm tra sẽ trả lời gì khi $n$ lớn?
2. Tính chất “đồ thị có ít nhất một cạnh” có di truyền không? Tính chất “đồ thị không có cạnh nào” có di truyền không?
3. Trong @prop:rmvl-sample, số $q$ phải lớn đến đâu để có sai số $\frac{1}{100}$ với xác suất $\frac{2}{3}$?
:::
