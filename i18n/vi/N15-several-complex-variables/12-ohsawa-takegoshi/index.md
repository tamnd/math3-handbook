---
title: "Định lý thác triển Ohsawa-Takegoshi"
source: content/N15-several-complex-variables/12-ohsawa-takegoshi/index.md
source_hash: "5eae4f5b"
translator: agent
reviewed_by: ""
---

Cho một tập giả lồi $\Omega \subseteq \mathbb{C}^{n-1} \times D(0, R)$ và một hàm chỉnh hình $f$ trên mặt cắt $\Omega'$ ứng với $z_n = 0$, như trong @fig:otex-problem. Chương 6 thác triển $f$ lên $\Omega$. Thác triển này phải lớn đến mức nào? Câu trả lời là một định lý với hằng số tốt nhất: có một thác triển $F$ thỏa mãn
$$ \int_\Omega \lvert F \rvert^2 e^{-\varphi} \, d\lambda \le \pi R^2 \int_{\Omega'} \lvert f \rvert^2 e^{-\varphi} \, d\lambda . $$ {#eq:otex-goal}
Hằng số này không phụ thuộc vào hình dạng của $\Omega$, cũng không phụ thuộc vào trọng $\varphi$, và $\varphi$ có thể là một hàm đa điều hòa dưới bất kỳ.

::: figure fig:otex-problem {fig=n15-otex-problem width=0.8}
Một tập $\Omega$, mặt cắt $\Omega'$ của tập này và các giá trị cần tìm. Hàm $f$ chỉ được cho trên mặt cắt.
:::

Trong chứng minh, ta dùng định lý Hörmander với hai trọng và với hai hàm một biến khớp với nhau. Sau đó ta chọn các $\varphi$ đặc biệt và thu được các định lý về nhân Bergman, về các cực điểm của hàm đa điều hòa dưới và về các tích phân của $e^{-\varphi}$.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu định lý thác triển, và tính hằng số của định lý đối với các đĩa và các hình vành khăn;
- giải thích vai trò của hai trọng và của cực điểm trên mặt cắt trong chứng minh;
- chặn dưới một nhân Bergman;
- xấp xỉ một hàm đa điều hòa dưới bằng các lôgarit của các hàm chỉnh hình, và chứng minh định lý Siu;
- tìm các số Lelong và các iđêan nhân tử trong các ví dụ;
- chỉ ra rằng các nhân Bergman của các mặt cắt của một tập giả lồi biến thiên một cách đa điều hòa dưới.

## Kiến thức cần có

Từ các chương trước ta dùng:

- Chương 1: @prop:hsev-mean, @eq:hsev-l2-mean, @eq:hsev-l2-bound và @thm:hsev-montel;
- Chương 4: @prop:plsh-subharmonic cùng với @eq:plsh-derivative và @eq:plsh-regular, @prop:plsh-calculus, @eq:plsh-levi-chi, @prop:plsh-operations, @thm:plsh-exhaustion;
- Chương 5: @lem:dbar-levi-norm, @def:dbar-minimal, @thm:dbar-hormander, @thm:dbar-singular, @thm:dbar-smooth, @lem:dbar-vanish;
- Chương 11: @thm:berg-kernel, @thm:berg-transform, @prop:berg-weight, @eq:berg-annulus.

Các Mục 12.7 và 12.8 còn dùng @def:aset-analytic, @cor:wprp-families, @thm:wprp-noetherian, @cor:ochr-calculus, @lem:lvpb-jet và @cor:acmp-embeds.

Từ N6 ta dùng @thm:mct-monotone, @thm:mct-fatou và @prop:lsp-mollify. Từ N5 ta dùng @thm:harm-dirichlet-disc, @thm:harm-harnack, @thm:harm-harnack-principle và @thm:rmt-riemann-mapping.

Như trước, $D(a, r)$ là một đĩa, $\Delta = D(0, 1)$, $B(a, r)$ là một hình cầu, và $\lambda$ là độ đo Lebesgue. Các chương trình nằm ở `examples/N15/extension/`.
