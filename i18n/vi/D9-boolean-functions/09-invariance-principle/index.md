---
title: "Không gian Gauss và nguyên lý bất biến"
source: content/D9-boolean-functions/09-invariance-principle/index.md
source_hash: "d8b285b2"
translator: agent
reviewed_by: ""
---

Định lý giới hạn trung tâm nói rằng một tổng của nhiều dấu nhỏ độc lập trông giống một biến Gauss. Chương này đặt cùng câu hỏi đó cho các đa thức bậc cao hơn của các dấu. Câu trả lời là nguyên lý bất biến (invariance principle) của Mossel, O'Donnell và Oleszkiewicz. Cho $F$ là một đa thức đa tuyến tính có bậc không quá $k$, cho $x$ là các dấu ngẫu nhiên có phân phối đều và $G$ là các biến Gauss chuẩn tắc độc lập. Với mỗi hàm thử $\psi$ có đạo hàm cấp bốn bị chặn,
$$ \big\lvert \mathbb{E}[\psi(F(x))] - \mathbb{E}[\psi(F(G))] \big\rvert \le \frac{\lVert \psi'''' \rVert_\infty}{12} \, 9^k \sum_{t = 1}^n \operatorname{Inf}_t[F]^2 . $$
Vậy nếu bậc cố định và mọi độ ảnh hưởng đều nhỏ, thì đa thức hầu như không phân biệt được các bit ngẫu nhiên với các biến Gauss. Nửa đầu của chương xây dựng không gian cho phía Gauss. Nửa này trình bày các vectơ Gauss tương quan, toán tử nhiễu Gauss, các đa thức Hermite và bất đẳng thức siêu co trong không gian Gauss. Nửa sau chứng minh nguyên lý theo từng biến một, và mở rộng nó cho các hàm thử không trơn. Mục cuối chuẩn bị cho chứng minh định lý “hàm đa số là ổn định nhất” (majority is stablest) ở Chương 10. @fig:gsip-histograms so sánh hai phía cho một đa thức có các độ ảnh hưởng nhỏ và cho một đa thức có các độ ảnh hưởng lớn, hai ví dụ của @sec:gsip-opening.

::: figure fig:gsip-histograms {fig=d9-gsip-histograms width=0.95}
Bên trái: phân phối của tổng vòng $f$ với $n = 200$, khi thay các dấu có phân phối đều vào (các cột) và khi thay các biến Gauss vào (đường cong). Bên phải: phân phối của $x_1 x_2$, với hai nguyên tử có khối lượng $\frac{1}{2}$ cho các dấu, so với mật độ $K_0(\lvert u \rvert)/\pi$ của $g_1 g_2$, bị cắt ở độ cao $1$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- làm việc với các vectơ Gauss tương quan với hệ số $\rho$ và toán tử nhiễu Gauss $U_\rho$, và chứng minh rằng $U_\rho$ đối xứng, là một phép co trên mỗi $L^p(\gamma_n)$ và là một nửa nhóm;
- khai triển một hàm của $L^2(\gamma_n)$ theo các đa thức Hermite $h_\alpha$, chứng minh rằng các đa thức này tạo thành một cơ sở trực chuẩn, và tính $U_\rho f$ và $\operatorname{Stab}_\rho[f]$ từ khai triển;
- suy ra bất đẳng thức siêu co trong không gian Gauss từ bất đẳng thức trên hình lập phương bằng định lý giới hạn trung tâm;
- chứng minh nguyên lý bất biến với hằng số tường minh $\frac{1}{12} 9^k$, và dùng nó cho các hàm thử Lipschitz và, ở bậc $1$, cho các hàm phân phối;
- lấy một hàm $f$ trên hình lập phương có giá trị trong $[a, b]$ và có các độ ảnh hưởng bậc thấp đều nhỏ, và chỉ ra rằng dạng Gauss của $T_{1 - \gamma} f$ gần $[a, b]$.

## Kiến thức cần có

Từ cuốn sách này, bạn cần:

- khai triển Fourier và đẳng thức Parseval (@thm:wcub-expansion, @thm:wcub-parseval);
- các độ ảnh hưởng trên một không gian tích của @sec:infl-product, với @def:infl-product-influence và @ex:infl-multilinear;
- [[noise-operator|toán tử nhiễu]] và độ ổn định với nhiễu (@def:nstb-correlated, @def:nstb-noise-operator, @prop:nstb-noise-operator) và công thức Sheppard (@lem:nstb-sheppard);
- [[hypercontractive-inequality|bất đẳng thức siêu co]] (@thm:hypc-main) và bổ đề Bonami cho các biến khác (@prop:hypc-biased).

Về xác suất, bạn cần:

- các [[gaussian-random-vector|vectơ Gauss]] (@def:lind-gaussian-vector, @prop:lind-gaussian-linear) và hàm sinh mômen của phân phối chuẩn (@prop:mgf-normal);
- hội tụ yếu (@def:wconv-weak), định lý giới hạn trung tâm trong $\mathbb{R}^d$ (@thm:lind-multivariate) và tính duy nhất của hàm đặc trưng (@prop:chf-vector-uniqueness);
- định lý Berry-Esseen (@thm:lind-berry-esseen).

Về lý thuyết độ đo, bạn cần:

- các [[lp-norm|chuẩn $L^p$]] (@def:lsp-norm), bất đẳng thức Hölder (@thm:lsp-holder), các lớp trù mật của @thm:lsp-dense và tính đầy đủ của $L^2$ (@thm:lsp-riesz-fischer);
- các định lý Fubini và Tonelli (@thm:fub-fubini, @thm:fub-tonelli), định lý hội tụ bị trội (@thm:mct-dominated) và bổ đề Fatou (@thm:mct-fatou);
- phép lấy đạo hàm dưới dấu tích phân (@thm:mct-parameter-derivative).
