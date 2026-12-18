---
title: "Tích phân Lebesgue"
source: content/N6-measure/05-lebesgue-integral/index.md
source_hash: "dcb3df7b"
translator: agent
reviewed_by: ""
---

Một hàm đơn giản nhận một vài giá trị, mỗi giá trị trên một tập đo được. Diện tích của nó dễ tính: mỗi giá trị nhân với độ đo của tập mà hàm nhận giá trị đó. Trong @fig:lint-opening hàm đơn giản nhận bốn giá trị dưới đồ thị của $f$, và mỗi tầng có màu riêng. Tầng trên cùng có độ cao $2$ và nằm trên một tập có độ đo khoảng $0.56$, nên nó góp khoảng $1.11$ vào diện tích. Bốn tầng cộng lại cho khoảng $3.76$, trong khi diện tích dưới $f$ là khoảng $4.44$. Chương 4 đã chỉ ra rằng các hàm bậc thang như vậy tăng lên tới $f$. Chương này để chúng tăng lên, và gọi giới hạn các diện tích của chúng là tích phân của $f$.

::: figure fig:lint-opening {fig=n6-lint-opening width=0.9}
Hàm $f(x) = 1 + \sin(3x)/2 + x/4$ trên $[0, 3]$ và hàm đơn giản $\varphi = \frac12 \lfloor 2f \rfloor$ nằm dưới nó. Mỗi giá trị của $\varphi$ có màu riêng, và tập của nó là một hợp các khoảng. Diện tích dưới $\varphi$ là tổng của bốn giá trị nhân với độ đo các tập của chúng, khoảng $0.5 \cdot 0.46 + 1 \cdot 1.11 + 1.5 \cdot 0.87 + 2 \cdot 0.56 \approx 3.76$.
:::

Tích phân của một hàm đơn giản là một tổng hữu hạn, và nó không phụ thuộc vào cách ta viết hàm (@sec:lint-simple). Tích phân của một hàm đo được $f \ge 0$ là cận trên đúng của tích phân các hàm đơn giản nằm dưới $f$, và mọi dãy tăng các hàm đơn giản dần tới $f$ đều đạt tới nó (@sec:lint-nonnegative). Theo độ đo đếm tích phân là một tổng, và theo một khối lượng điểm nó là một giá trị (@sec:lint-examples). Một hàm có cả hai dấu là hiệu của phần dương và phần âm của nó, và nó khả tích khi $\int |f| < \infty$ (@sec:lint-integrable). Tích phân mới trùng với tích phân Riemann của N1 và với tích phân của N3, và nó khắt khe hơn với tích phân suy rộng (@sec:lint-riemann). Cuối cùng, tích phân trên một tập hành xử tốt dưới phép tịnh tiến và phép vị tự, và các tập nhỏ chỉ mang một phần nhỏ của nó (@sec:lint-functional). Mục Liên kết chỉ ra rằng kỳ vọng của P1 chính là tích phân này.

## Mục tiêu

Sau chương này bạn có thể:

- tính tích phân của một hàm đơn giản từ bất kỳ dạng nào của nó;
- định nghĩa tích phân của một hàm đo được $f \ge 0$, và tính nó từ một dãy tăng các hàm đơn giản;
- viết tổng của chuỗi và tổng có trọng số dưới dạng tích phân theo độ đo đếm và khối lượng điểm;
- quyết định một hàm có khả tích hay không, và dùng tính tuyến tính, $|\int f| \le \int |f|$ và bất đẳng thức Markov;
- chứng minh rằng một hàm khả tích Riemann có cùng tích phân Lebesgue, và phân biệt các tích phân suy rộng hội tụ tuyệt đối với các tích phân còn lại;
- dùng tích phân trên một tập, cách nó hành xử dưới phép tịnh tiến và phép vị tự, và tính liên tục tuyệt đối của nó.

## Kiến thức cần có

Từ Chương 2 bạn cần độ đo và tính liên tục của nó (@def:salg-measure, @thm:salg-continuity) và độ đo đếm cùng độ đo Dirac (@ex:salg-measure-examples). Từ Chương 3 bạn cần độ đo Lebesgue (@def:omeas-lebesgue-measure) và cách nó hành xử dưới phép tịnh tiến và phép vị tự (@prop:omeas-translate-line, @prop:omeas-dilation). Từ Chương 4 bạn cần hàm đo được (@def:mfn-measurable, @thm:mfn-operations), hàm đơn giản (@def:mfn-simple) và các hàm bậc thang của chúng (@thm:mfn-simple-approx), và các thay đổi trên một tập không (@prop:mfn-ae-change). Từ N1 bạn cần tích phân Riemann (@def:riemann-integral) và tích phân suy rộng (@def:improper-integral). Từ N3 bạn cần tiêu chuẩn Lebesgue (@thm:leb-criterion).
