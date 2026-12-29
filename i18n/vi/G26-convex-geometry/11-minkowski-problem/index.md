---
title: "Bài toán Minkowski"
source: content/G26-convex-geometry/11-minkowski-problem/index.md
source_hash: "fd9fb6b8"
translator: agent
reviewed_by: ""
---

Lấy năm vectơ trong mặt phẳng có tổng bằng $0$. Sắp chúng theo góc rồi đặt chúng nối tiếp nhau, gốc của mỗi vectơ trùng với ngọn của vectơ trước nó. Đường gấp khúc này khép kín, và nó là biên của một ngũ giác lồi (@fig:mnkp-edges). Độ dài của các cạnh và hướng của các pháp tuyến ngoài chỉ phụ thuộc vào các vectơ đã cho. Vậy một đa giác lồi được xác định, sai khác một phép tịnh tiến, bởi các cạnh của nó xem như các vectơ.

::: figure fig:mnkp-edges {fig=g26-mnkp-edges width=0.9}
(a) Năm vectơ có tổng bằng $0$, vẽ từ gốc tọa độ. (b) Cũng các vectơ đó, xếp theo thứ tự các góc của chúng, gốc của mỗi vectơ trùng với ngọn của vectơ trước nó. Chúng tạo thành biên của ngũ giác lồi trong @ex:mnkp-pentagon. Mỗi cạnh mang pháp tuyến ngoài đơn vị của nó.
:::

Trong không gian, một đa diện lồi có các mặt tối đa, và mỗi mặt tối đa có một diện tích và một pháp tuyến ngoài đơn vị. Minkowski hỏi những danh sách pháp tuyến và diện tích nào đến từ một đa diện lồi, và ông đã trả lời câu hỏi đó [@boroczkylutwakyangzhang2013, Section 1]. Tổng của các diện tích nhân với các pháp tuyến phải bằng $0$, và các pháp tuyến không được cùng nằm trong một nửa mặt cầu đóng. Hai điều kiện này cũng là điều kiện đủ, và đa diện lồi là duy nhất, sai khác một phép tịnh tiến.

Với một vật thể lồi $K$ tổng quát, độ đo diện tích mặt $S_K$ của Chương 6 thay cho danh sách các mặt tối đa. Bài toán Minkowski hỏi những độ đo nào trên mặt cầu là độ đo diện tích mặt. Chương này đưa ra câu trả lời đầy đủ. Một độ đo hữu hạn $\mu$ trên $S^{n-1}$ là $S_K$ của một vật thể $K$ có điểm trong khi và chỉ khi $\int u \, d\mu(u) = 0$ và $\mu$ không tập trung trên một mặt cầu con lớn nào. Khi đó $K$ là duy nhất, sai khác một phép tịnh tiến.

Các chứng minh dùng những công cụ của các chương trước. Tính duy nhất suy ra từ bất đẳng thức thứ nhất của Minkowski và trường hợp dấu bằng xảy ra của nó. Sự tồn tại cho các đa diện lồi suy ra từ một bài toán tìm giá trị lớn nhất: trong các đa diện lồi có các pháp tuyến cho trước, lấy đa diện lồi có thể tích lớn nhất khi một hàm tuyến tính của các số tựa có giá trị cố định. Khi đó phương pháp Lagrange cho đúng các diện tích cần tìm. Sự tồn tại cho các độ đo tổng quát suy ra từ phép xấp xỉ bằng đa diện lồi, định lý chọn Blaschke và tính liên tục yếu của $S_K$.

Nửa sau của chương chuyển sang tính đối xứng tâm. Vật thể hình chiếu $\Pi K$ có hàm tựa $u \mapsto |K|u^\perp|_{n-1}$, diện tích bóng của $K$ theo hướng $u$. Hàm tựa này là biến đổi cosin của $S_K$. Ta chứng minh rằng biến đổi cosin của một độ đo chẵn xác định độ đo đó. Chứng minh dùng tích phân của các đạo hàm của một hàm Gauss và không cần giải tích điều hòa. Từ đó suy ra định lý Alexandrov: một vật thể đối xứng tâm có điểm trong được xác định, sai khác một phép tịnh tiến trong các vật thể đối xứng tâm, bởi diện tích các bóng của nó. Cũng kết quả này mô tả các zonoid. Mục cuối tính $S_K$ cho các vật thể trơn, khi mật độ của nó là nghịch đảo của độ cong Gauss, và phát biểu định lý về tính chính quy của Cheng và Yau.

## Mục tiêu

Sau chương này bạn có thể:

- tính độ đo diện tích mặt của các đa giác, các đa diện lồi và các vật thể cong đơn giản, và kiểm tra hai điều kiện cần;
- chứng minh rằng một vật thể có điểm trong được xác định bởi độ đo diện tích mặt của nó, sai khác một phép tịnh tiến;
- dựng đa diện lồi có các pháp tuyến và diện tích cho trước bằng một bài toán tìm giá trị lớn nhất, và tính nó bằng một chương trình;
- chứng minh định lý tồn tại cho các độ đo tổng quát, lập tổng Blaschke và chứng minh bất đẳng thức Kneser-Süss;
- chứng minh rằng biến đổi cosin của một độ đo chẵn xác định độ đo đó, và quyết định xem một vật thể có phải là zonoid hay không;
- tính các vật thể hình chiếu và chứng minh định lý hình chiếu của Alexandrov;
- tính mật độ của $S_K$ cho các vật thể trơn từ hàm tựa và từ độ cong Gauss.

## Kiến thức cần có

Từ Chương 2 của sách này bạn cần hàm tựa cùng các quy tắc của nó (@thm:cbod-support, @prop:cbod-support-rules), khoảng cách giữa các vật thể (@prop:cbod-metric) và định lý chọn Blaschke (@thm:cbod-blaschke). Bạn cũng cần phép xấp xỉ bằng đa diện lồi (@thm:cbod-polytopes), các vật thể trơn (@def:cbod-smooth-body) và các mặt của một vật thể và của một tổng (@cor:cbod-gradient, @cor:cbod-face-sum). Từ Chương 3 bạn cần định lý Minkowski-Weyl (@thm:pltp-main), các mặt tối đa (@thm:pltp-facets) và các mặt của một zonotope (@prop:pltp-zonotope). Từ Chương 5 bạn cần bất đẳng thức Brunn-Minkowski cùng trường hợp dấu bằng xảy ra của nó (@thm:brmk-compact, @thm:brmk-equality). Từ Chương 6 bạn cần thể tích hỗn hợp cùng các quy tắc của nó (@thm:mixv-rules, @thm:mixv-first) và các độ đo diện tích (@thm:mixv-area-measure, @def:mixv-area-measure, @prop:mixv-ball-measure, @prop:mixv-flat). Bạn cũng cần các mặt tối đa của một đa diện lồi (@prop:mixv-closed), công thức Cauchy (@thm:mixv-cauchy), thể tích của một zonotope (@thm:mixv-zonotope) và các vật thể trơn (@thm:mixv-smooth). Từ Chương 8 bạn cần diện tích mặt của một vật thể (@def:isym-surface-area), và từ Chương 10 bạn cần khái niệm zonoid (@sec:plbd-cases) và bất đẳng thức Blaschke-Santaló (@thm:plbd-blaschke-santalo).

Từ N2 bạn cần phương pháp Lagrange (@thm:lagrange-one-constraint), định lý hàm ngược (@thm:inverse-function) và đạo hàm của một hàm có các đạo hàm riêng liên tục (@thm:c1-implies-differentiable). Từ N3 bạn cần định lý Stone-Weierstrass (@thm:sw-stone-weierstrass). Từ N6 bạn cần tính liên tục của độ đo (@thm:salg-continuity), các định lý Tonelli và Fubini (@thm:fub-tonelli, @thm:fub-fubini) và định lý hội tụ bị trội (@thm:mct-dominated). Bạn cũng cần phép đổi biến tuyến tính (@thm:cvar-linear), tọa độ cực và tích phân Gauss (@thm:cvar-polar, @prop:cvar-gaussian, @prop:cvar-sphere-area), và định lý Riesz cùng sự hội tụ yếu (@thm:rmk-riesz, @thm:rmk-regular, @def:rmk-weak-convergence).
