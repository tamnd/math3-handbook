---
title: "Quỹ đạo tuần hoàn và định lý Poincaré-Bendixson"
source: content/N4-ordinary-differential-equations/12-poincare-bendixson/index.md
source_hash: "d0aab266"
translator: agent
reviewed_by: ""
---

Năm 1926, kỹ sư Balthasar van der Pol nghiên cứu một mạch điện có đèn ba cực, mạch này tự nó dao động mãi. Dòng điện của nó tuân theo $x'' - \mu (1 - x^2) x' + x = 0$ với một hằng số $\mu > 0$. Số hạng $-\mu (1 - x^2) x'$ là một lực ma sát đẩy thêm khi $|x| < 1$ và hãm lại khi $|x| > 1$. @fig:pbt-opening cho thấy điều xảy ra: các dao động nhỏ lớn dần, các dao động lớn nhỏ dần, và tất cả đều ổn định trên một quỹ đạo đóng, bất kể trạng thái ban đầu. Một quỹ đạo đóng cô lập như vậy là một chu trình giới hạn. Phương trình không có công thức cho các nghiệm, vậy làm sao ta chứng minh được rằng quỹ đạo đóng đó tồn tại?

::: figure fig:pbt-opening {fig=n4-pbt-opening width=0.75}
Các quỹ đạo của hệ van der Pol $x' = y$, $y' = -x + (1 - x^2) y$, trường hợp $\mu = 1$. Một quỹ đạo bắt đầu gần điểm cân bằng không ổn định $(0, 0)$ xoắn ra ngoài, và một quỹ đạo bắt đầu ở xa xoắn vào trong. Cả hai đều dần tới chu trình giới hạn (màu nhấn), chu trình này đạt tới $|x| = 2.009$ và có chu kỳ $6.663$.
:::

Câu trả lời của chương này là một định lý chỉ đúng trong mặt phẳng. Một nghiệm ở lại trong một miền bị chặn và không dần tới các điểm cân bằng thì phải dần tới một quỹ đạo tuần hoàn. Đây là định lý của Poincaré và Bendixson. Chứng minh của nó dựa trên định lý đường cong Jordan: một đường cong đóng cắt mặt phẳng thành hai mảnh, và một quỹ đạo đã cắt qua một đoạn thẳng thì không thể cắt ngược lại. Để dùng định lý, ta dựng một miền bẫy, một tập bị chặn mà các quỹ đạo đi vào và không bao giờ rời khỏi, và ta chứng tỏ rằng nó không chứa điểm cân bằng nào, hoặc chỉ chứa một điểm đẩy. Đạo hàm của ánh xạ quay về một đoạn thẳng sau đó quyết định quỹ đạo tuần hoàn có hút hay không, và hóa ra nó là hàm mũ của tích phân của divergence trên một chu kỳ.

## Mục tiêu

Sau chương này bạn có thể:

- phân biệt quỹ đạo tuần hoàn với chu trình giới hạn, và tìm các chu trình giới hạn của một hệ ở dạng cực;
- định nghĩa tập giới hạn $\omega$ của một nghiệm và chứng minh rằng với một nghiệm bị chặn nó khác rỗng, compact, liên thông và bất biến;
- chứng minh rằng một quỹ đạo gặp một đoạn cắt ngang theo một dãy đơn điệu, và rằng một tập giới hạn $\omega$ gặp đoạn đó nhiều nhất một lần;
- phát biểu và chứng minh định lý Poincaré-Bendixson, và mô tả các tập giới hạn chứa điểm cân bằng;
- dựng các miền bẫy và dùng chúng để chứng minh rằng phương trình van der Pol và mô hình đường phân của Sel'kov có quỹ đạo tuần hoàn;
- tính ánh xạ Poincaré của một quỹ đạo tuần hoàn, liên hệ đạo hàm của nó với các nhân tử Floquet và với divergence, và quyết định tính ổn định của một chu trình giới hạn;
- giải thích vì sao không có gì giống định lý này đúng trong chiều ba.

## Kiến thức cần có

Từ Chương 3 bạn cần dòng, quỹ đạo và tập bất biến (@def:exu-flow, @def:exu-orbit, @def:exu-invariant), và từ Chương 4 tính liên tục và khả vi của dòng (@prop:dep-flow-continuous, @thm:dep-differentiable) cùng công thức Liouville (@thm:dep-liouville). Chương 5 cho các nhân tử Floquet (@def:lvar-floquet-multiplier), Chương 9 các điểm cân bằng đẩy (@prop:lzn-repelling), và Chương 10 các tính chất đầu tiên của điểm giới hạn (@lem:lyap-limit-set). Từ Chương 11 ta dùng các quỹ đạo đóng bao quanh điểm cân bằng (@thm:phpl-orbit-encloses) và tiêu chuẩn Dulac (@thm:phpl-dulac). Từ N2 bạn cần định lý đường cong Jordan (@thm:jordan-curve) và định lý hàm ẩn (@thm:implicit-function).
