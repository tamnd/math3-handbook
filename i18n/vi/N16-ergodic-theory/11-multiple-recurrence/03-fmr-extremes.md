---
title: "Hai trường hợp dễ"
source: content/N16-ergodic-theory/11-multiple-recurrence/03-fmr-extremes.md
source_hash: "401476f1"
translator: agent
reviewed_by: ""
---

Ta phải chứng minh @eq:fmr-positive cho mỗi hệ. Ta được chọn hệ: chỉ cần xét các hệ ergodic trên các không gian chuẩn. Với hai loại hệ ergodic, chứng minh rất ngắn.

## Quy về các hệ ergodic

::: proposition prop:fmr-ergodic-reduction (Các hệ ergodic là đủ)
Cho $k \ge 1$. Giả sử @eq:fmr-positive đúng với mỗi tập có độ đo dương trong mỗi hệ ergodic chuẩn khả nghịch. Khi đó nó đúng với mỗi tập có độ đo dương trong mỗi hệ.
:::

::: proof
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ và $\mu(A) > 0$.

*Một không gian chuẩn.* Đặt $\varphi(x) = \big( 1_A(T^n x) \big)_{n \ge 0}$. Đây là một ánh xạ đo được tới $Y = \{0, 1\}^{\mathbb{N}}$, và $\varphi(Tx) = \sigma \varphi(x)$ với phép dịch $\sigma$. Vậy $\sigma$ bảo toàn độ đo $\nu = \varphi_* \mu$. Đặt $C = \{ y : y_0 = 1 \}$. Khi đó $T^{-m}A = \varphi^{-1}(\sigma^{-m}C)$ với mỗi $m \ge 0$. Vậy $\mu(A \cap T^{-n}A \cap \dots \cap T^{-(k-1)n}A)$ không đổi nếu ta thay $A$, $\mu$ và $T$ bằng $C$, $\nu$ và $\sigma$. Hệ mới là hệ chuẩn.

*Ánh xạ ngược.* Theo @thm:mps-natural-extension có một ánh xạ nhân tử từ một hệ chuẩn khả nghịch tới phép dịch trên $(Y, \nu)$. Như trên, nghịch ảnh của $C$ cho cùng các số đó. Vậy ta có thể giả sử chính $(X, \mathcal{B}, \mu, T)$ là chuẩn và khả nghịch.

*Các phần ergodic.* Gọi $\mu_x$ là các phần ergodic của $\mu$ (@thm:edc-ergodic-decomposition). Với hầu mọi $x$ hệ $(X, \mathcal{B}, \mu_x, T)$ là chuẩn, khả nghịch và ergodic. Gọi $a_N(x)$ là trung bình trong @eq:fmr-positive đối với độ đo $\mu_x$. Theo giả thiết $\liminf_N a_N(x) > 0$ với hầu mọi $x$ có $\mu_x(A) > 0$. Các $x$ này tạo thành một tập có độ đo dương, vì $\int \mu_x(A) \, d\mu(x) = \mu(A) > 0$. Theo @eq:edc-decomposition trung bình đối với $\mu$ là $\int a_N \, d\mu$. Bổ đề Fatou (@thm:mct-fatou) cho
$$ \liminf_{N \to \infty} \int a_N \, d\mu \ge \int \liminf_{N \to \infty} a_N \, d\mu > 0 . $$
:::

## Trường hợp trộn yếu

Cho $T$ trộn yếu. Khi đó @eq:wmx-szemeredi nói rằng các trung bình trong @eq:fmr-positive dần tới $\mu(A)^k$. Đây là giá trị cho $k$ biến cố độc lập. Vậy định lý đúng trong trường hợp này, và ta biết giới hạn.

## Trường hợp compact

Ở đầu kia là các hàm mà quỹ đạo gần như trở về điểm xuất phát. Khi đó tất cả các tập $T^{-jn}A$ đều gần $A$ với cùng một thời điểm tốt $n$. Ta so sánh các tích bằng cận sau đây, ở đây và trong chứng minh của @thm:fmr-weak-mixing-extension.

::: lemma lem:fmr-telescope (Tích của các hàm gần nhau)
Cho $\rho$ là một độ đo xác suất, và cho $f_1, \dots, f_k, g_1, \dots, g_k$ là các hàm đo được với $\lvert f_j \rvert \le 1$ và $\lvert g_j \rvert \le 1$. Khi đó theo chuẩn của $L^2(\rho)$
$$ \Big\lVert \prod_{j=1}^{k} f_j - \prod_{j=1}^{k} g_j \Big\rVert \le \sum_{j=1}^{k} \lVert f_j - g_j \rVert . $$ {#eq:fmr-telescope}
Nói riêng, các tích phân của hai tích khác nhau không quá vế phải.
:::

::: proof
Hiệu của hai tích là tổng của $g_1 \cdots g_{j-1} \, (f_j - g_j) \, f_{j+1} \cdots f_k$ theo $j$, vì các số hạng kề nhau triệt tiêu. Trong mỗi số hạng, các thừa số khác có giá trị tuyệt đối không quá $1$. Với các tích phân, hãy dùng $\lvert \int h \, d\rho \rvert \le \lVert h \rVert$.
:::

Một tập trong một không gian mêtric là *hoàn toàn bị chặn* nếu với mỗi $\varepsilon > 0$ có hữu hạn hình cầu bán kính $\varepsilon$ phủ nó. Quỹ đạo của $f$ là tập các hàm $U^n f = f \circ T^n$ với $n \ge 0$.

::: theorem thm:fmr-compact (Trường hợp compact)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ tùy ý, và cho $f : X \to [0, 1]$ đo được với $\int f \, d\mu > 0$. Giả sử quỹ đạo của $f$ hoàn toàn bị chặn trong $L^2(\mu)$. Khi đó với mỗi $k \ge 1$ tập các $n \ge 1$ thỏa mãn
$$ \int f \cdot U^n f \cdot U^{2n} f \cdots U^{(k-1)n} f \, d\mu > \frac12 \int f^k \, d\mu $$ {#eq:fmr-compact}
là một tập syndetic. Vậy giới hạn dưới của các trung bình của vế trái theo $0 \le n < N$ là dương.
:::

::: proof
*Các thời điểm tốt.* Cho $\varepsilon > 0$. Có hữu hạn hình cầu bán kính $\frac\varepsilon2$ phủ quỹ đạo. Trong mỗi hình cầu có chứa điểm của quỹ đạo, lấy một điểm như vậy. Ta được $n_1, \dots, n_r \ge 0$ sao cho mỗi $U^m f$ với $m \ge 0$ cách một trong các $U^{n_i} f$ một khoảng nhỏ hơn $\varepsilon$. Gọi $L$ là số $n_i$ lớn nhất. Cho $M \ge 1$, và chọn $i$ cho $m = M + L$. Số $n = M + L - n_i$ thuộc $[M, M + L]$. Vì $U$ là một phép đẳng cự, $\lVert U^n f - f \rVert = \lVert U^{M + L} f - U^{n_i} f \rVert < \varepsilon$. Vậy trong $L + 1$ số nguyên dương liên tiếp bất kỳ có một $n$ với $\lVert U^n f - f \rVert < \varepsilon$.

*Các tích.* Với một $n$ như vậy ta có $\lVert U^{jn} f - f \rVert \le \sum_{i<j} \lVert U^{in}(U^n f - f) \rVert \le j \varepsilon$. Theo @lem:fmr-telescope vế trái của @eq:fmr-compact khác $\int f^k \, d\mu$ không quá $\sum_{j<k} j \varepsilon = \frac{k(k-1)}{2} \varepsilon$. Ta có $\int f^k \, d\mu \ge ( \int f \, d\mu )^k > 0$ theo bất đẳng thức Hölder. Vậy $\varepsilon = \frac{1}{k^2} \int f^k \, d\mu$ cho @eq:fmr-compact.

*Các trung bình.* Vế trái của @eq:fmr-compact không bao giờ âm. Một khối gồm $L + 1$ số nguyên dương liên tiếp chứa một thời điểm tốt, nên giới hạn dưới của các trung bình ít nhất là $\frac{1}{2(L+1)} \int f^k \, d\mu$.
:::

Những hàm nào có quỹ đạo hoàn toàn bị chặn? Cho $f$ thuộc bao tuyến tính đóng $H_d$ của các hàm riêng, và cho $\varepsilon > 0$. Có một tổng hữu hạn $g = \sum_i c_i e_i$ các hàm riêng với $\lVert f - g \rVert < \varepsilon$. Quỹ đạo của $g$ nằm trong tập các hàm $\sum_i c_i z_i e_i$ với $\lvert z_i \rvert = 1$, và tập này compact. Vậy có hữu hạn hình cầu bán kính $\varepsilon$ phủ quỹ đạo của $g$. Các hình cầu cùng tâm với bán kính $2\varepsilon$ phủ quỹ đạo của $f$, vì $\lVert U^n f - U^n g \rVert < \varepsilon$. Do đó @thm:fmr-compact đúng với mọi $f \in H_d$ có giá trị trong $[0, 1]$. Nói riêng, nó chứng minh @eq:fmr-positive cho mỗi hệ có phổ rời rạc.

::: example ex:fmr-two-cases (Một phép quay và một phép dịch Markov)
Cho $T$ là phép quay của đường tròn theo một số vô tỉ $\alpha$, cho $m$ là độ dài và $A = [0, 0.1)$. Ta viết $\lVert t \rVert$ cho khoảng cách từ $t$ tới số nguyên gần nhất. Các điểm $x$, $x + t$ và $x + 2t$ đều nằm trong $A$ với một tập các $x$ có độ đo
$$ c(t) = m\big( A \cap (A - t) \cap (A - 2t) \big) = \max(0, \; 0.1 - 2 \lVert t \rVert) . $$ {#eq:fmr-rotation}
Các bội $n\alpha$ phân bố đều (@thm:erg-weyl). Vậy các trung bình của $c(n\alpha)$ dần tới
$$ \int_0^1 c(t) \, dt = 2 \int_0^{0.05} (0.1 - 2t) \, dt = 0.005 . $$ {#eq:fmr-rotation-mean}
Với một ánh xạ trộn yếu và một tập có độ đo $0.1$ giới hạn là $0.1^3 = 0.001$. Với hai tập thay cho ba tập, cả hai giới hạn đều là $0.01$. Vậy chỉ sự quay lại bội ba nhìn thấy sự khác nhau. @fig:fmr-two-cases cho thấy các số với mỗi $n$.
:::

::: figure fig:fmr-two-cases {fig=n16-fmr-two-cases width=0.95 panels=2}
Độ đo của $A \cap T^{-n}A \cap T^{-2n}A$ với các tập có độ đo $0.1$. Trái: phép quay theo $\sqrt2 - 1$. Phải: một phép dịch Markov trộn có hai trạng thái. Các đường nét đứt là giới hạn của các trung bình, $0.005$ và $0.001$.
:::

## Kế hoạch của chứng minh

Một hệ tổng quát không compact và cũng không trộn yếu. Xét tích lệch $F(x, y) = (x + \alpha, y + x)$ của @ex:kpm-skew. Các hàm của $x$ có quỹ đạo hoàn toàn bị chặn, còn sóng $e^{2\pi i y}$ trực giao với mỗi ảnh của nó qua $F^n$ với $n \ne 0$. Nhưng trên mỗi $x$ cố định, các ảnh của $e^{2\pi i y}$ là các bội của cùng một hàm. Vậy $F$ là compact tương đối với tọa độ thứ nhất của nó. Ý tưởng của Furstenberg là xây dựng mỗi hệ theo các bước, mỗi bước là compact hoặc trộn yếu tương đối với bước trước đó (@fig:fmr-tower).

::: figure fig:fmr-tower {fig=n16-fmr-tower width=0.8}
Cái tháp. Nó bắt đầu với nhân tử gồm một điểm. Chừng nào mở rộng từ $\mathcal{Y}$ đến $\mathcal{B}$ chưa trộn yếu, ta còn có một mở rộng compact $\mathcal{Z}$ của $\mathcal{Y}$. Tại một bước giới hạn ta lấy σ-đại số do xích sinh ra.
:::

Từ đây trở đi, giả sử hệ là chuẩn, khả nghịch và ergodic. Ta làm việc với các σ-đại số bất biến $\mathcal{Y} \subseteq \mathcal{B}$ thay cho các ánh xạ nhân tử (@thm:edc-factors). Tạm gọi $\mathcal{Y}$ là *tốt* nếu @eq:fmr-positive đúng với mỗi $A \in \mathcal{Y}$ có độ đo dương và mỗi $k$. Chứng minh có sáu bước.

1. Ta có σ-đại số tầm thường là tốt.
2. Hợp của một xích các σ-đại số tốt sinh ra một σ-đại số tốt (@lem:fmr-chain).
3. Nếu $\mathcal{B}$ là một mở rộng trộn yếu của một $\mathcal{Y}$ tốt, thì $\mathcal{B}$ là tốt (@thm:fmr-weak-mixing-extension).
4. Một mở rộng compact của một $\mathcal{Y}$ tốt là tốt (@thm:fmr-compact-extension).
5. Nếu $\mathcal{B}$ không phải là một mở rộng trộn yếu của $\mathcal{Y}$, thì có một $\mathcal{Z}$ thực sự lớn hơn là một mở rộng compact của $\mathcal{Y}$ (@thm:fmr-dichotomy).
6. Theo bổ đề Zorn có một σ-đại số tốt tối đại. Theo các bước 3, 4 và 5 nó là $\mathcal{B}$.

Trước khi làm điều này, ta xét ba số hạng. Ở đó một nhân tử compact là đủ.

::: check chk:fmr-extremes
1. Cho $T$ là ánh xạ đồng nhất. Các trung bình trong @eq:fmr-positive là gì?
2. Trong @ex:fmr-two-cases thay $0.1$ bằng $\delta \le \frac13$. Giới hạn với phép quay là gì?
3. Cho $T$ là một chu trình gồm $q$ điểm có trọng số bằng nhau, và cho $A$ là một điểm. Tính giới hạn trong @eq:fmr-positive với mọi $k \ge 2$.
:::
