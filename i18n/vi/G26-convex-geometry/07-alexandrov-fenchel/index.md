---
title: "Bất đẳng thức Alexandrov-Fenchel"
source: content/G26-convex-geometry/07-alexandrov-fenchel/index.md
source_hash: "b38f1a29"
translator: agent
reviewed_by: ""
---

Lấy hai vật thể lồi $K$ và $L$ trong mặt phẳng. Theo Chương 6, diện tích của $K + tL$ là đa thức bậc hai $\operatorname{vol}(K) + 2V(K, L)t + \operatorname{vol}(L)t^2$, và bất đẳng thức thứ nhất của Minkowski nói rằng $V(K, L)^2 \ge \operatorname{vol}(K) \operatorname{vol}(L)$. Vậy đa thức này có nghiệm thực khi $K$ và $L$ có điểm trong. Trong các số chiều cao hơn, cùng phát biểu đó đúng cho mỗi cặp vị trí của một thể tích hỗn hợp. Với các vật thể lồi $K, L, C_3, \dots, C_n$ trong $\mathbb{R}^n$,
$$ V(K, L, C_3, \dots, C_n)^2 \ge V(K, K, C_3, \dots, C_n) \, V(L, L, C_3, \dots, C_n) . $$
Đây là bất đẳng thức Alexandrov-Fenchel. Nó trông giống bất đẳng thức Cauchy-Schwarz, nhưng dấu bất đẳng thức lại theo chiều ngược. Lý do là dạng toàn phương $x \mapsto V(x, x, C_3, \dots, C_n)$ có đúng một hướng dương, giống như dạng $x_1^2 - x_2^2 - \dots - x_m^2$ của thuyết tương đối.

Với các hình chữ nhật $K = [0, 1] \times [0, 2]$ và $L = [0, 2] \times [0, 1]$, diện tích của $K + tL$ là $(1 + 2t)(2 + t) = 2 + 5t + 2t^2$, có hai nghiệm thực $-2$ và $-1/2$. Ở đây $V(K, L) = 5/2$ và $(5/2)^2 \ge 2 \cdot 2$. Phần (a) của @fig:alfe-rectangles vẽ $K$, $L$ và $K + L$. Phần (b) vẽ đường hypebol của các hình chữ nhật có diện tích $2$; hypebol này đi qua $K$ và $L$.

::: figure fig:alfe-rectangles {fig=g26-alfe-rectangles width=0.9}
(a) Các hình chữ nhật $K = [0, 1] \times [0, 2]$ và $L = [0, 2] \times [0, 1]$ cùng tổng của chúng $K + L = [0, 3]^2$. (b) Mặt phẳng của các vectơ cạnh $(a, b)$, với đường hypebol $ab = 2$ của các hình chữ nhật có diện tích $2$, các điểm $K = (1, 2)$ và $L = (2, 1)$, và đoạn thẳng nối hai điểm đó; đoạn thẳng này nằm phía trên hypebol.
:::

Chương này chứng minh đầy đủ bất đẳng thức. Ta theo phương pháp của Shenfeld và van Handel [@shenfeldvanhandel2019]. Với các đa diện lồi có chung một quạt pháp tuyến, thể tích hỗn hợp trở thành một dạng đa tuyến tính đối xứng trên một không gian $\mathbb{R}^m$ gồm các số tựa của các mặt tối đa. Các mặt tối đa của các đa diện như vậy lập thành những lớp cùng loại có số chiều nhỏ hơn một đơn vị. Một phép quy nạp theo số chiều, một ma trận có một vectơ riêng dương và một bổ đề nhỏ về các ma trận đối xứng có các phần tử ngoài đường chéo không âm sẽ cho bất đẳng thức. Một phép lấy giới hạn với nhiễu chung của Chương 3 mở rộng nó cho mọi vật thể lồi.

Bất đẳng thức có nhiều hệ quả. Các thể tích hỗn hợp như $V(K[n - j], L[j])$ lập thành các dãy lõm loga, bất đẳng thức Brunn-Minkowski tổng quát đúng cho mỗi thể tích hỗn hợp, và các tích phân quermass thỏa mãn một họ bất đẳng thức chứa bất đẳng thức đẳng chu. Cùng phương pháp đó chứng minh bất đẳng thức Alexandrov cho biệt thức hỗn hợp của các ma trận xác định dương, và từ đó một bất đẳng thức bậc hai cho vĩnh thức. Stanley dùng bất đẳng thức này để chứng minh rằng số các mở rộng tuyến tính của một tập sắp thứ tự với một phần tử cố định ở vị trí $i$ lập thành một dãy lõm loga. Mục cuối cho thấy dấu bằng có thể xảy ra với các vật thể có hình dạng khác nhau, và phát biểu các kết quả gần đây về trường hợp dấu bằng xảy ra cùng với nguồn của chúng.

Trong cả chương, $n \ge 2$, trừ khi một phát biểu nói khác.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định một dạng song tuyến tính đối xứng có đúng một hướng dương hay không, và dùng bất đẳng thức Cauchy-Schwarz đảo chiều;
- chứng minh rằng một ma trận đối xứng bất khả quy có các phần tử ngoài đường chéo không âm có trị riêng lớn nhất là trị riêng đơn với một vectơ riêng dương;
- mô tả thể tích hỗn hợp của một lớp các đa diện đơn đẳng cấu mạnh dưới dạng một dạng đa tuyến tính, và tính ma trận của nó cho các đa giác và các hộp;
- chứng minh bất đẳng thức Alexandrov-Fenchel, trước hết cho các đa diện như vậy rồi cho mọi vật thể lồi;
- suy ra các dãy lõm loga của thể tích hỗn hợp, bất đẳng thức Brunn-Minkowski tổng quát và các bất đẳng thức giữa các tích phân quermass;
- chứng minh bất đẳng thức Alexandrov cho biệt thức hỗn hợp và bất đẳng thức bậc hai cho vĩnh thức;
- chứng minh bất đẳng thức Stanley cho các mở rộng tuyến tính của một tập sắp thứ tự;
- cho các ví dụ về dấu bằng với các vật thể không vị tự với nhau, và phát biểu những điều đã biết về trường hợp dấu bằng xảy ra.

## Kiến thức cần có

Từ Chương 2 của sách này bạn cần hàm tựa và khoảng cách giữa các vật thể lồi (@def:cbod-support-function, @prop:cbod-support-rules, @prop:cbod-metric) và phép xấp xỉ bằng đa diện lồi (@thm:cbod-polytopes). Từ Chương 3 bạn cần các mặt và các mặt tối đa của đa diện lồi (@prop:pltp-faces, @thm:pltp-facets, @def:pltp-simple, @prop:pltp-ridge), quạt pháp tuyến và tính đẳng cấu mạnh (@prop:pltp-fan, @lem:pltp-simple-fan, @def:pltp-strongly-isomorphic, @prop:pltp-strong-fan, @prop:pltp-sum). Bạn cũng cần các đa diện được dịch chuyển của Mục 3.7 (@prop:pltp-simple-stable, @thm:pltp-common-perturbation) và định lý Minkowski-Weyl (@thm:pltp-main). Từ Chương 4 bạn cần tính liên thông của đồ thị các mặt tối đa (@cor:fltc-facet-graph), và một bài tập dùng g-định lý (@thm:fltc-g-theorem). Hai nhận xét so sánh các kết quả với Chương 5 (@thm:brmk-compact, @thm:brmk-sections), nhưng không chứng minh nào dùng chương đó. Từ Chương 6 bạn cần thể tích hỗn hợp, các quy tắc của nó và công thức theo các mặt tối đa (@thm:mixv-rules, @prop:mixv-facet-formula, @prop:mixv-positive, @thm:mixv-first, @eq:mixv-binomial) và thể tích hỗn hợp của các hộp (@prop:mixv-boxes). Bạn cũng cần các tích phân quermass và công thức Steiner (@def:mixv-quermassintegral, @thm:mixv-steiner) và biệt thức hỗn hợp (@def:mixv-mixed-discriminant). Một bài tập dùng độ đo diện tích hỗn hợp (@thm:mixv-area-measure).

Từ A1 bạn cần bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz), định thức (@thm:det-formula, @prop:cofactor-expansion), ma trận đối xứng và các trị riêng của chúng (@thm:symmetric-real-eigenvalues, @thm:spectral-real, @cor:principal-axes, @thm:rayleigh) và ma trận xác định dương (@def:positive-definite, @def:positive-semidefinite).
