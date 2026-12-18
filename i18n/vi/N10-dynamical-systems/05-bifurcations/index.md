---
title: Rẽ nhánh của các điểm cân bằng và các quỹ đạo tuần hoàn
source: content/N10-dynamical-systems/05-bifurcations/index.md
source_hash: "392f9624"
translator: agent
reviewed_by: ""
---

Chương 4 đã chỉ ra rằng một điểm bất động hyperbolic tồn tại tiếp qua mọi thay đổi nhỏ của ánh xạ. Trong một họ ánh xạ $f_\mu$, tham số $\mu$ vẫn có thể đưa một điểm bất động tới một chỗ mà tại đó nó không còn hyperbolic, và ở đó chân dung pha có thể thay đổi. Với một điểm bất động của một ánh xạ trong mặt phẳng, có ba cách rời khỏi các ánh xạ hyperbolic. Một nhân tử thực đạt tới $1$, một nhân tử thực đạt tới $-1$, hoặc một cặp nhân tử phức đạt tới đường tròn đơn vị. Với một điểm cân bằng của một dòng, một trị riêng đạt tới $0$, hoặc một cặp trị riêng đạt tới trục ảo. @fig:bif-opening vẽ bốn biểu đồ rẽ nhánh thu được.

::: figure fig:bif-opening {fig=n10-bif-opening panels=4 width=1.0}
Bốn biểu đồ rẽ nhánh, với tham số $\mu$ theo chiều ngang và trạng thái $x$ theo chiều dọc; các nhánh hút vẽ nét liền (màu nhấn) và các nhánh đẩy vẽ nét đứt. (a) Rẽ nhánh gấp của $x' = \mu - x^2$. (b) Rẽ nhánh xuyên tới hạn của $x' = \mu x - x^2$. (c) Rẽ nhánh chĩa của $x' = \mu x - x^3$. (d) Rẽ nhánh lật của ánh xạ logistic $x \mapsto \mu x(1 - x)$ tại $\mu = 3$: điểm bất động $1 - 1/\mu$ và hai điểm của chu trình $2$ điểm mới.
:::

Mỗi rẽ nhánh này có một phép thử theo một vài đạo hàm tại điểm tới hạn, và một họ mẫu mà mọi họ thỏa phép thử đều tương đương với nó gần điểm đó. Chương này chứng minh các phép thử. Nó bắt đầu với các rẽ nhánh của một biến thực: rẽ nhánh gấp, tại đó một nhân tử đi qua $1$, và rẽ nhánh xuyên tới hạn. Sau đó một phép đổi biến loại bỏ các số hạng Taylor không quan trọng, và phần còn lại là dạng chuẩn. Trong dạng chuẩn, rẽ nhánh Hopf của N4 có một chứng minh ngắn, với một dấu quyết định quỹ đạo tuần hoàn nằm ở phía nào của tham số tới hạn. Rẽ nhánh lật, tại một nhân tử $-1$, nhân đôi chu kỳ, và ta chứng minh rẽ nhánh lật đầu tiên của ánh xạ logistic. Một cặp nhân tử phức trên đường tròn đơn vị cho một đường tròn bất biến, đó là rẽ nhánh Neimark-Sacker. Mục cuối rời khỏi lân cận của điểm bất động: các quỹ đạo tuần hoàn cũng có thể sinh ra hoặc mất đi tại một vòng lặp đồng luân hoặc trên một đường tròn bất biến.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định, theo các đạo hàm tại một điểm, một họ có rẽ nhánh gấp, xuyên tới hạn, lật hay Hopf tại đó hay không, và các điểm hoặc các quỹ đạo mới nằm ở phía nào;
- chứng minh định lý yên-nút cho các ánh xạ và định lý rẽ nhánh lật, và tính các nhân tử của các điểm bất động và các chu trình mới;
- loại bỏ các số hạng không cộng hưởng của một khai triển Taylor bằng một phép đổi biến, và gọi tên các dạng chuẩn của các rẽ nhánh;
- tính hệ số Lyapunov thứ nhất của một hệ phẳng, bằng tay và bằng @alg:bif-lyapunov-coefficient, và dự đoán kích thước và tính ổn định của quỹ đạo tuần hoàn của một rẽ nhánh Hopf;
- đi theo một nhánh các điểm bất động bằng @alg:bif-continuation, và định vị các điểm gấp và các điểm lật của nó;
- nhận ra một rẽ nhánh Neimark-Sacker và các rẽ nhánh toàn cục tại một vòng lặp đồng luân và trên một đường tròn bất biến.

## Kiến thức cần có

Từ N4 bạn cần các rẽ nhánh của đường pha (@def:foe-bifurcation, @prop:foe-saddle-node, @eq:foe-pitchfork) và định lý rẽ nhánh Hopf như đã phát biểu ở đó (@thm:lzn-hopf). Từ Chương 1 bạn cần các nhân tử của các chu trình (@prop:orb-cycle-derivative) và ánh xạ Poincaré (@thm:orb-poincare-map). Từ Chương 2 bạn cần các điểm bất động hyperbolic (@def:hgr-hyperbolic-fixed-point), các cộng hưởng (@def:hgr-resonance) và định lý Hartman-Grobman (@thm:hgr-hartman-grobman). Từ Chương 3 bạn cần đa tạp tâm (@thm:stm-center-manifold), và từ Chương 4 sự tồn tại tiếp của các điểm bất động hyperbolic (@thm:sst-persistence). Từ N3 bạn cần định lý hàm ẩn (@thm:bder-implicit-function).
