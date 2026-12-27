---
title: "Nhân Bergman và hình học CR"
source: content/N15-several-complex-variables/11-bergman-kernel/index.md
source_hash: "4743aa8d"
translator: agent
reviewed_by: ""
---

Xét tất cả các hàm chỉnh hình $f$ trên một miền $\Omega$ với $\int_\Omega \lvert f \rvert^2 \, d\lambda \le 1$, và cố định một điểm $a \in \Omega$. Giá trị $\lvert f(a) \rvert$ có thể lớn đến mức nào? Trên đĩa đơn vị và với $a$ thực, hàm tốt nhất là
$$ f_a(z) = \frac{1 - a^2}{\sqrt\pi \, (1 - a z)^2} , \qquad f_a(a) = \frac{1}{\sqrt\pi \, (1 - a^2)} . $$ {#eq:berg-disc-best}
@fig:berg-extremal cho thấy hai hàm trong số này. Không có hàm nào với tích phân không vượt quá 1 có thể vượt lên trên đường cong nét đứt, và mỗi $f_a$ chạm vào đường cong này tại điểm $a$.

::: figure fig:berg-extremal {fig=n15-berg-extremal width=0.75}
Đĩa đơn vị, trên trục thực: hàm tốt nhất với $a = 0$, hàm tốt nhất với $a = \frac12$, và giá trị lớn nhất có thể đạt được tại mỗi điểm $x$ (đường nét đứt).
:::

Bình phương của giá trị lớn nhất là *nhân Bergman* $K_\Omega(a, a)$. Một ánh xạ song chỉnh hình làm nhân thay đổi bởi một thừa số, là bình phương giá trị tuyệt đối của định thức Jacobi của ánh xạ đó. Vậy nhân mang trong mình hình học của $\Omega$: nhân cho ta một mêtric mà mọi tự đẳng cấu đều giữ nguyên, và nhân tăng ở biên với tốc độ do dạng Levi quyết định.

Nửa sau của chương nói về chính biên của miền. Một siêu mặt thực trong $\mathbb{C}^n$ giữ lại một phần của các phương trình Cauchy-Riemann. Các nghiệm của phần này là các hàm CR, và với các giả thiết thích hợp, chúng là các giá trị biên của các hàm chỉnh hình. Một phương trình trong số này, với một vế phải trơn, không có nghiệm nào cả.

## Mục tiêu

Sau chương này bạn có thể:

- giải thích vì sao không gian các hàm chỉnh hình bình phương khả tích có một nhân tái sinh, và tính nhân này từ một cơ sở trực giao;
- dùng quy tắc biến đổi để chỉ ra rằng hai miền không song chỉnh hình với nhau;
- định nghĩa mêtric Bergman và chứng minh rằng mêtric này bất biến và, trên các miền thích hợp, đầy đủ;
- tìm độ tăng của nhân tại một điểm biên giả lồi mạnh;
- viết ra các phương trình Cauchy-Riemann tiếp xúc của một siêu mặt và kiểm tra xem một hàm có phải là hàm CR hay không;
- thác triển các hàm CR từ toàn bộ biên, và từ một mảnh có dạng Levi dương;
- chứng minh rằng phương trình Lewy không có nghiệm đối với một số vế phải trơn.

## Kiến thức cần có

Từ Chương 1 ta dùng:

- giá trị trung bình và các đánh giá: @eq:hsev-mean, @eq:hsev-l2-mean, @eq:hsev-l2-bound, @prop:hsev-estimates;
- giới hạn và tính duy nhất: @thm:hsev-weierstrass, @thm:hsev-montel, @thm:hsev-identity, @thm:hsev-maximum, @prop:hsev-osgood;
- ánh xạ: @prop:hsev-jacobian, @thm:hsev-inverse, @prop:hsev-automorphisms, @thm:hsev-cartan, @thm:hsev-poincare.

Từ Chương 2 ta dùng @thm:hart-laurent, @prop:hart-transform, @eq:hart-pompeiu-compact và @thm:hart-compact. Từ Chương 4 ta dùng:

- dạng Levi, @prop:plsh-levi-form, cùng với @eq:plsh-levi-map, @lem:plsh-change và ví dụ @eq:plsh-ball;
- @prop:plsh-calculus, các điểm giả lồi mạnh, @def:plsh-strong, cùng với @lem:plsh-strong và @eq:plsh-second-order.

Chương 5 cho ta các nghiệm trơn của phương trình $\bar\partial$ kèm theo một cận, @thm:dbar-smooth, và thêm @lem:dbar-vanish và @def:dbar-minimal.

Từ N7 ta dùng không gian Hilbert: @thm:hilb-riesz-frechet, @thm:hilb-parseval, @thm:hilb-decomposition. Từ N6 ta dùng @thm:lsp-riesz-fischer, @thm:mct-fatou, @thm:fub-fubini và @thm:cvar-change-of-variables. Từ N5 ta dùng @prop:cint-green, @thm:harm-schwarz-reflection, @prop:gz-beta-gamma và @thm:rmt-riemann-mapping. G4 cho ta các hàm cắt trơn, @prop:pou-cutoff.

Như trước, $\Delta$ là đĩa đơn vị, $B_n$ là hình cầu đơn vị trong $\mathbb{C}^n$, $\langle z, w \rangle = \sum z_j \bar w_j$, và $\lambda$ là độ đo Lebesgue. Tích trong $(g, f)$ của hai hàm là tuyến tính theo $f$. Các chương trình nằm ở `examples/N15/bergman/`.
