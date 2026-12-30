---
title: "Vành nguyên thủy và định lý trù mật Jacobson"
source: content/A18-noncommutative-rings/05-primitive-rings-density/index.md
source_hash: "3eb03557"
translator: agent
reviewed_by: ""
---

Một vành tác động lên mỗi môđun đơn của nó. Định lý trù mật Jacobson nói rằng tác động này phong phú nhất có thể. Vành đưa mọi danh sách hữu hạn các vectơ độc lập trên vành chia của môđun tới bất kỳ danh sách nào khác có cùng độ dài. Một vành có một môđun đơn trung thành là vành nguyên thủy trái. Theo định lý, một vành nguyên thủy trái là một vành ma trận trên một vành chia $D$, hoặc mọi vành ma trận $M_n(D)$ đều là vành thương của một vành con nào đó của vành nguyên thủy đó. Từ đây ta được hai định lý về vành nói chung. Nếu mọi $x$ trong một vành thỏa $x^{n(x)} = x$ với một $n(x) > 1$ nào đó, thì vành đó giao hoán. Nếu một đại số trên một trường $k$ có số chiều nhỏ hơn $\lvert k \rvert$, thì căn của nó là nil. @fig:prmt-opening cho thấy câu hỏi mở đầu chương.

::: figure fig:prmt-opening {fig=a18-prmt-opening width=0.9}
Toán tử vi phân $a = x + (1 - x^2) \partial + (\tfrac12 x^3 - x) \partial^2$ của $A_1(\mathbb{Q})$ đưa $1$ tới $x$, $x$ tới $1$ và $x^2$ tới $0$. Một hệ phương trình tam giác tìm ra nó trong @sec:prmt-opening. Định lý trù mật cho một phần tử như vậy với các giá trị cho trước trên các vectơ độc lập bất kỳ của một môđun đơn bất kỳ.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- xác định xem một vành có phải là vành nguyên thủy trái hay không, và tìm một môđun đơn trung thành cùng với vành chia $D$ của nó;
- chứng minh định lý trù mật, và dùng nó để tìm các phần tử của vành nhận các giá trị cho trước;
- mô tả một vành nguyên thủy trái dưới dạng $M_n(D)$ hoặc qua các vành thương $M_n(D)$ của các vành con của nó, và chỉ ra rằng một vành nguyên thủy trái và Artin trái là vành đơn;
- viết căn Jacobson thành giao của các iđêan nguyên thủy, và đặt một vành nửa nguyên thủy vào trong một tích các vành nguyên thủy trái;
- chứng minh định lý Jacobson về các vành có $x^{n(x)} = x$ và định lý Amitsur về các căn nil.

## Kiến thức cần có

Bạn cần [[simple-module|môđun đơn]] và [[schur-lemma|bổ đề Schur]] từ A6 (@def:ssm-simple-module, @prop:ssm-simple-cyclic, @thm:ssm-schur). Bạn cần [[jacobson-radical|căn Jacobson]] (@def:jrad-jacobson-radical, @thm:jrad-characterizations, @prop:jrad-nil-in-radical, @thm:jrad-artinian-nilpotent), các vành ma trận trên một [[division-ring|vành chia]] (@thm:artw-matrix-simple, @thm:artw-artin-wedderburn), và [[wedderburn-little-theorem|định lý nhỏ Wedderburn]] (@thm:csa-little-wedderburn). Từ A2, bạn cần cơ sở và số chiều trong trường hợp vô hạn chiều (@thm:fld-basis-exists, @thm:fld-dimension-invariant) và [[zorns-lemma|bổ đề Zorn]] (@thm:fld-zorn). Từ Chương 1, bạn cần [[weyl-algebra|đại số Weyl]] và việc nó là vành đơn (@thm:weya-simple). Từ Chương 3, bạn cần [[prime-ring|vành nguyên tố]] và [[semiprime-ring|vành nửa nguyên tố]] (@def:prsr-prime, @def:prsr-semiprime, @prop:prsr-artinian).
