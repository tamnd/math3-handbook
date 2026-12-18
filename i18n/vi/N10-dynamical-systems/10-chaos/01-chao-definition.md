---
title: Hỗn loạn nghĩa là gì
source: content/N10-dynamical-systems/10-chaos/01-chao-definition.md
source_hash: "c80f3dee"
translator: agent
reviewed_by: ""
---

Ánh xạ logistic $L(x) = 4x(1 - x)$ cho thấy cùng hiệu ứng như hệ Lorenz, chỉ với một biến. @fig:chao-sensitive theo dõi hai quỹ đạo bắt đầu cách nhau $10^{-10}$. Khoảng cách của chúng trung bình nhân đôi sau mỗi bước, nên sau khoảng $32$ bước nó lớn bằng cả khoảng. Một máy tính lưu $16$ chữ số mất một chữ số nhị phân của điểm đầu sau mỗi bước, và sau $53$ bước nó không còn chữ số nào.

::: figure fig:chao-sensitive {fig=n10-chao-sensitive panels=1 width=0.8}
Khoảng cách $|x_n - y_n|$ của các quỹ đạo của $x_0 = 0.3$ và $y_0 = 0.3 + 10^{-10}$ dưới $L(x) = 4x(1 - x)$, theo thang logarit, với $0 \le n \le 45$, tính với $60$ chữ số thập phân. Đường nét đứt là $10^{-10} \cdot 2^n$. Khoảng cách đi theo nó, đôi khi thấp hơn một chút, cho tới khi đạt $0.4$ gần $n = 32$, và sau đó nó lang thang bên dưới $1$.
:::

Riêng sự phụ thuộc nhạy cảm thì chưa phải là hỗn loạn. Ánh xạ $x \mapsto 2x$ của đường thẳng thực tách mọi cặp quỹ đạo, nhưng mọi quỹ đạo trừ $0$ đều đi ra vô cực theo cách trật tự nhất. Hỗn loạn cần các quỹ đạo quay lại và trộn lẫn. Định nghĩa của Devaney đòi hỏi hai kiểu quay lại. Cho $f \colon X \to X$ là một ánh xạ liên tục của một không gian mêtric. Ánh xạ có sự phụ thuộc nhạy cảm vào điều kiện ban đầu nếu có một $\delta > 0$ sao cho với mọi $x \in X$ và mọi $\varepsilon > 0$ có một điểm $y$ với $d(x, y) < \varepsilon$ và một $n \ge 0$ với $d(f^n(x), f^n(y)) \ge \delta$. Đây là @def:dep-sensitive của N4, với thời gian $t$ được thay bằng bước $n$.

::: definition def:chao-devaney (Hỗn loạn theo nghĩa Devaney)
Một ánh xạ liên tục $f \colon X \to X$ của một không gian mêtric là **hỗn loạn theo nghĩa Devaney** nếu

1. $f$ bắc cầu tô pô (@def:symb-transitive),
2. các điểm tuần hoàn của $f$ trù mật trong $X$, và
3. $f$ có sự phụ thuộc nhạy cảm vào điều kiện ban đầu.
:::

Điều kiện thứ nhất nói rằng các quỹ đạo đi từ mọi miền tới mọi miền khác, nên không gian không thể tách thành hai mảnh mở bất biến. Điều kiện thứ hai cho một bộ khung trù mật gồm các quỹ đạo trật tự. Điều kiện thứ ba làm cho các quỹ đạo không thể dự đoán ở một độ chính xác cố định. Hóa ra điều kiện thứ ba là hệ quả của hai điều kiện đầu.

::: theorem thm:chao-banks (Banks, Brooks, Cairns, Davis và Stacey)
Cho $X$ là một không gian mêtric vô hạn, và cho $f \colon X \to X$ liên tục, bắc cầu tô pô và có các điểm tuần hoàn trù mật. Khi đó $f$ có sự phụ thuộc nhạy cảm vào điều kiện ban đầu.
:::

::: proof
Một tập con hữu hạn trù mật của $X$ sẽ đóng, nên nó sẽ là toàn bộ $X$. Vậy $f$ có vô hạn điểm tuần hoàn, và hai trong số đó, $q_1$ và $q_2$, có các quỹ đạo rời nhau $O_1$ và $O_2$. Đặt $\delta_0 = d(O_1, O_2) > 0$, khoảng cách nhỏ nhất từ một điểm của $O_1$ tới một điểm của $O_2$. Theo bất đẳng thức tam giác, với mọi $x \in X$ một trong hai quỹ đạo có khoảng cách ít nhất $\delta_0/2$ tới $x$. Đặt $\delta = \delta_0/8$.

Cho $x \in X$ và $0 < \varepsilon < \delta$, và cho $U$ là hình cầu bán kính $\varepsilon$ quanh $x$. Lấy một điểm tuần hoàn $p \in U$, có chu kỳ $n$, và một điểm tuần hoàn $q$ mà quỹ đạo có khoảng cách ít nhất $4\delta$ tới $x$. Tập
$$ V = \bigcap_{i = 0}^{n} f^{-i}\bigl(B(f^i(q), \delta)\bigr) $$
là mở, và nó chứa $q$. Theo tính bắc cầu có một $y \in U$ và một $k \ge 1$ với $f^k(y) \in V$. Chọn $j$ với $0 \le nj - k \le n$, và đặt $m = nj$. Khi đó $f^m(p) = p$, và $f^m(y) = f^{m - k}(f^k(y))$ nằm trong khoảng $\delta$ quanh $f^{m - k}(q)$. Mà $d(p, f^{m - k}(q)) \ge 4\delta - \varepsilon > 3\delta$, nên
$$ d(f^m(p), f^m(y)) \ge d(p, f^{m - k}(q)) - d(f^{m - k}(q), f^m(y)) > 2\delta . $$
Vậy $f^m(x)$ có khoảng cách ít nhất $\delta$ tới $f^m(p)$ hoặc tới $f^m(y)$, và cả $p$ lẫn $y$ đều nằm trong khoảng $\varepsilon$ quanh $x$.
:::

Định lý làm cho định nghĩa dễ kiểm tra: chỉ hai điều kiện đầu cần phải chứng minh.

::: proposition prop:chao-examples (Các ánh xạ hỗn loạn)
Các ánh xạ sau là hỗn loạn theo nghĩa Devaney: phép dịch $\sigma$ trên $\Sigma_N$ với $N \ge 2$, ánh xạ lều $T$ và ánh xạ logistic $L = f_4$ trên $[0, 1]$, và ánh xạ con mèo $f_A$ trên $T^2$.
:::

::: proof
Theo @thm:chao-banks ta cần tính bắc cầu và các điểm tuần hoàn trù mật. Với phép dịch, các điểm tuần hoàn trù mật theo @thm:symb-shift, và có một quỹ đạo trù mật theo @prop:symb-dense-orbit, nên $\sigma$ bắc cầu.

Với ánh xạ lều, $T^n$ tuyến tính với hệ số góc $\pm 2^n$ trên mỗi khoảng $I_{n,j} = [j 2^{-n}, (j + 1) 2^{-n}]$, và nó biến $I_{n,j}$ lên $[0, 1]$. Vậy $T^n(x) - x$ đổi dấu trên $I_{n,j}$, nên theo @thm:intermediate-value khoảng này chứa một điểm có chu kỳ $n$. Mọi tập mở chứa một $I_{n,j}$ nào đó, nên các điểm tuần hoàn trù mật, và $T^n$ biến tập mở đó lên $[0, 1]$, nên $T$ bắc cầu.

Phép liên hợp $h$ của @prop:orb-tent-logistic là một phép đồng phôi với $h \circ T = L \circ h$. Nó biến điểm tuần hoàn thành điểm tuần hoàn và tập mở thành tập mở, nên cả hai tính chất chuyển từ $T$ sang $L$.

Với ánh xạ con mèo, các điểm tuần hoàn trù mật theo @prop:sst-cat-periodic. Cho $e_u$ là vectơ riêng đơn vị của $A$ ứng với $\lambda = \frac{3 + \sqrt5}{2}$. Theo @prop:sst-cat-dense-lines và tính compact của $T^2$, với mọi $r > 0$ có một độ dài $\ell_r$ sao cho mọi đoạn $\{ z + t e_u : 0 \le t \le \ell_r \}$ gặp mọi hình cầu bán kính $r$. Một tập mở $U$ chứa một đoạn $\{ z + t e_u : 0 \le t \le \ell \}$, và $f_A^n$ biến nó lên một đoạn có độ dài $\lambda^n \ell$ cùng hướng. Khi $\lambda^n \ell \ge \ell_r$, đoạn này gặp mọi hình cầu bán kính $r$, nên $f_A$ bắc cầu.
:::

Ánh xạ nhân đôi cũng hỗn loạn (@exr:chao-doubling-devaney). Một phép liên hợp giữa các không gian compact giữ nguyên sự phụ thuộc nhạy cảm, nhưng trên các không gian khác thì có thể không (@exr:chao-banks-finite). Chứng minh ở trên tránh vấn đề đó bằng cách chỉ chuyển hai điều kiện đầu qua phép liên hợp.

::: pitfall pit:chao-li-yorke
Từ hỗn loạn có nhiều hơn một nghĩa. Li và Yorke dùng nó cho một ánh xạ có một tập xáo trộn (@def:logi-scrambled), và @thm:logi-li-yorke cho một tập như vậy từ một điểm có chu kỳ ba. Một ánh xạ có thể hỗn loạn theo nghĩa đó mà vẫn có một chu trình hút mà hầu hết mọi quỹ đạo đều tiến tới, như ánh xạ logistic tại $\mu = 3.835$. Định nghĩa của Devaney liên quan tới toàn bộ $X$, nên nó loại trừ trường hợp này. Các tác giả khác đòi hỏi entropy tô pô dương, chủ đề của mục tiếp theo.
:::

::: check chk:chao-definition
1. Phép quay $R_\alpha$ với $\alpha$ vô tỉ có hỗn loạn theo nghĩa Devaney không? Những điều kiện nào thỏa mãn?
2. Chứng minh rằng $T \circ T$ có đúng $4$ điểm bất động, và tìm chúng.
3. Trong chứng minh của @thm:chao-banks, tại sao hai quỹ đạo tuần hoàn phải rời nhau, chứ không chỉ là các điểm khác nhau?
:::
