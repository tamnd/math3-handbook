---
title: "Một không gian compact"
source: content/D7-extremal-combinatorics/11-graph-limits/04-glim-compactness.md
source_hash: "66009cae"
translator: agent
reviewed_by: ""
---

## Trung bình theo một phân hoạch

Cho $\mathcal{P}$ là một phân hoạch hữu hạn của $[0, 1]$ thành các tập Borel $S_1, \dots, S_k$, và cho $W$ là một graphon. Gọi $W_{\mathcal{P}}$ là hàm có giá trị trên $S_i \times S_j$ bằng giá trị trung bình của $W$ trên tập này, hoặc bằng 0 nếu $\lvert S_i \rvert \lvert S_j \rvert = 0$. Hàm này cũng là một graphon. Đó là kỳ vọng có điều kiện của $W$ theo phân hoạch của hình vuông thành các tập $S_i \times S_j$ (@prop:cexp-partition). @fig:glim-martingale cho thấy hàm này với các phân hoạch thành các khoảng.

::: figure fig:glim-martingale {fig=d7-glim-martingale width=1}
Các trung bình của graphon $W(x, y) = \min(x, y) / \max(x, y)$ trên các hình vuông có cạnh $\frac{1}{2}$, $\frac{1}{4}$ và $\frac{1}{8}$, và chính $W$. Độ xám của một hình vuông là trung bình của độ xám của bốn phần tư của nó trong hình tiếp theo. Vì vậy các hình tạo thành một martingale.
:::

Bổ đề chính quy yếu của Chương 4 có một dạng cho các graphon, với cùng chứng minh. @exr:glim-weak yêu cầu bạn viết chứng minh này.

::: lemma lem:glim-weak (Bổ đề chính quy yếu cho graphon)
Cho $W$ là một graphon, cho $0 < \varepsilon \le 1$, và cho $\mathcal{P}_0$ là một phân hoạch của $[0, 1]$ thành $m_0$ tập Borel. Khi đó $\mathcal{P}_0$ có một phân hoạch mịn hơn $\mathcal{P}$ với không quá $m_0 \, 4^{1/\varepsilon^2}$ phần và thỏa mãn $\lVert W - W_{\mathcal{P}} \rVert_\square \le \varepsilon$.
:::

Số phần không phụ thuộc vào $W$. Đây là lý do tại sao một dãy graphon có một giới hạn: sai khác một sai số $\varepsilon$, mỗi graphon của dãy được mô tả bằng một số lượng bị chặn các số thực, và các dãy số thực bị chặn có các dãy con hội tụ.

## Định lý

::: theorem thm:glim-compactness (Lovász và Szegedy)
Mọi dãy graphon $W_1, W_2, \dots$ đều có một dãy con $(W_{n_j})$ và một graphon $U$ sao cho $\delta_\square(W_{n_j}, U) \to 0$.
:::

Do đó không gian mêtric gồm các lớp graphon tương đương là compact.

::: proof
Kế hoạch: xấp xỉ mỗi $W_n$ bằng các trung bình trên các phân hoạch lồng nhau, với sai số $\frac{1}{k}$ ở bước $k$. Sắp xếp lại $[0, 1]$ để các phần trở thành các khoảng. Chọn một dãy con sao cho các trung bình hội tụ với mọi $k$. Các giới hạn của các trung bình tạo thành một martingale, và giới hạn của martingale này là $U$.

*Bước 1: các phân hoạch lồng nhau.* Có các số nguyên $1 = m_0 \le m_1 \le m_2 \le \dots$ không phụ thuộc vào $n$, và với mỗi $n$ có các phân hoạch $\mathcal{P}_{n,0}, \mathcal{P}_{n,1}, \dots$ của $[0, 1]$ như sau. Phân hoạch $\mathcal{P}_{n,0}$ có một phần. Với $k \ge 1$, phân hoạch $\mathcal{P}_{n,k}$ làm mịn $\mathcal{P}_{n,k-1}$, có $m_k$ phần và thỏa mãn
$$ \lVert W_n - (W_n)_{\mathcal{P}_{n,k}} \rVert_\square \le \frac{1}{k} \qquad (k \ge 1) . $$ {#eq:glim-nested}
Điều này suy ra từ @lem:glim-weak với $\varepsilon = \frac{1}{k}$. Ta cho phép các phần rỗng, và thêm các phần rỗng để mỗi phần của $\mathcal{P}_{n,k-1}$ được chia thành cùng một số $r_k$ phần, với $m_k = r_k m_{k-1}$. Ta đánh số các phần của $\mathcal{P}_{n,k}$ bằng $1, \dots, m_k$ sao cho $r_k$ phần đầu tiên nằm trong phần 1 của $\mathcal{P}_{n,k-1}$, $r_k$ phần tiếp theo nằm trong phần 2, và cứ thế tiếp tục.

*Bước 2: các khoảng.* Cố định $n$, và áp dụng Phần 3 của @lem:glim-rearrange cho $\mathcal{P}_{n,n}$ với cách đánh số này. Mỗi phần của $\mathcal{P}_{n,k}$ với $k \le n$ là hợp của các phần liên tiếp của $\mathcal{P}_{n,n}$. Vì vậy một phép sắp xếp lại của $[0, 1]$ biến các phần của mọi $\mathcal{P}_{n,k}$ với $k \le n$ thành các khoảng theo thứ tự số của chúng, sai khác các tập có độ đo 0. Phép sắp xếp lại này không làm thay đổi lớp của $W_n$, và @eq:glim-nested vẫn đúng. Do đó từ bây giờ ta có thể giả sử rằng $\mathcal{P}_{n,k}$ gồm các khoảng theo thứ tự này với mọi $k \le n$. Ta lấy các khoảng nửa mở, $[a, b)$, và bỏ điểm 1 ra ngoài.

*Bước 3: một dãy con.* Với $k \le n$, hàm bậc thang $W_{n,k} = (W_n)_{\mathcal{P}_{n,k}}$ được cho bởi $m_k - 1$ đầu mút của các khoảng và $m_k^2$ giá trị, tất cả đều thuộc $[0, 1]$. Với $k = 1$, có một dãy con mà dọc theo nó các số này hội tụ. Từ dãy con đó, ta lấy một dãy con cho $k = 2$, và cứ thế tiếp tục. Dãy đường chéo hội tụ với mọi $k$. Để bớt một chỉ số, ta lại gọi dãy này là $W_1, W_2, \dots$. Các giới hạn của các số ứng với $k$ xác định một phân hoạch $\mathcal{Q}_k$ của $[0, 1)$ thành $m_k$ khoảng, trong đó có thể có một số khoảng rỗng, và một hàm bậc thang $U_k$. Vì $\mathcal{P}_{n,k}$ làm mịn $\mathcal{P}_{n,k-1}$ với cùng cách đánh số cho mọi $n$, phân hoạch $\mathcal{Q}_k$ cũng làm mịn $\mathcal{Q}_{k-1}$. Nếu $(x, y)$ không nằm trên biên của một khối của $\mathcal{Q}_k$, thì $W_{n,k}(x, y) \to U_k(x, y)$ khi $n \to \infty$. Theo @cor:mct-bounded
$$ \lVert W_{n,k} - U_k \rVert_1 \to 0 \qquad (n \to \infty) \quad \text{với mỗi } k . $$ {#eq:glim-step-limit}

*Bước 4: một martingale.* Cho $R$ là một khối của $\mathcal{Q}_k$ có diện tích dương, và gọi $R_n$ là khối của $\mathcal{P}_{n,k}$ có cùng các số thứ tự. Với $n > k$, các hàm $W_{n,k}$ và $W_{n,k+1}$ là các trung bình của $W_n$ trên các khối, và $R_n$ là hợp của các khối của cả hai hàm. Do đó $\int_{R_n} W_{n,k+1} = \int_{R_n} W_n = \int_{R_n} W_{n,k}$. Diện tích của $R_n \mathbin{\triangle} R$ tiến tới 0, và cùng với @eq:glim-step-limit, ta được $\int_R U_{k+1} = \int_R U_k$. Trên $R$, hàm $U_k$ là hằng số. Theo @prop:cexp-partition, dãy $U_1, U_2, \dots$ là một martingale trên hình vuông với độ đo Lebesgue, theo các σ-đại số hữu hạn sinh bởi các khối có diện tích dương của $\mathcal{Q}_1, \mathcal{Q}_2, \dots$ (Ta bỏ qua hữu hạn khối có diện tích 0 ở mỗi bước.) Các giá trị của martingale này thuộc $[0, 1]$. Theo @prop:mconv-lp với $p = 2$, có một hàm $U$ sao cho $U_k \to U$ hầu khắp nơi và trong $L^2$, nên cũng trong $L^1$. Các hàm $U_k$ đối xứng và có giá trị trong $[0, 1]$, nên sau khi thay đổi trên một tập có độ đo 0, hàm $U$ là một graphon.

*Bước 5: khoảng cách.* Với $k \le n$, ta có
$$ \delta_\square(W_n, U) \le \lVert W_n - W_{n,k} \rVert_\square + \lVert W_{n,k} - U_k \rVert_1 + \lVert U_k - U \rVert_1 . $$
Số hạng thứ nhất không vượt quá $\frac{1}{k}$. Khi $n \to \infty$, số hạng thứ hai tiến tới 0. Do đó $\limsup_n \delta_\square(W_n, U) \le \frac{1}{k} + \lVert U_k - U \rVert_1$ với mọi $k$, và vế phải tiến tới 0 khi $k \to \infty$.
:::

Chứng minh này là một cỗ máy có hai bộ phận. Bổ đề yếu cho hữu hạn số với mỗi $k$, và martingale ghép các giới hạn ứng với các $k$ khác nhau lại với nhau. Ta không dùng chi tiết của cận cho số phần. Cận này chỉ cần giống nhau với mọi $n$.

Phát biểu tương tự sai với chuẩn $L^1$, ngay cả khi cho phép các phép sắp xếp lại (@exr:glim-not-l1-compact). Phát biểu này cũng sai nếu bỏ các phép sắp xếp lại: xem câu hỏi thứ hai dưới đây.

::: check chk:glim-compactness
1. Cho $W(x, y) = xy$, và cho $\mathcal{P}$ gồm hai nửa của $[0, 1]$. Tìm $W_{\mathcal{P}}$, và kiểm tra rằng $W$ và $W_{\mathcal{P}}$ có cùng mật độ cạnh.
2. Đặt $W_n(x, y) = 1$ nếu chữ số nhị phân thứ $n$ của $x$ và của $y$ bằng nhau, và bằng 0 nếu không. Tìm $\delta_\square(W_n, W_1)$, và chứng minh rằng $\lVert W_n - W_m \rVert_\square \ge \frac{1}{16}$ với $n \ne m$.
3. Chứng minh dùng ở chỗ nào giả thiết rằng các graphon có giá trị trong một khoảng bị chặn?
:::
