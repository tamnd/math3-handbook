---
title: "Đếm trạng thái liên kết"
source: content/N12-spectral-theory/09-min-max/06-mmax-bound-states.md
source_hash: "8cd706d9"
translator: agent
reviewed_by: ""
---

Với một toán tử Schrödinger $H = -\Delta + V$ có $\sigma_{ess}(H) = [0, \infty)$, các trị riêng âm là các trạng thái liên kết, và $N(0, H)$ đếm chúng. Theo bổ đề Glazman, $N(0, H) \ge N$ ngay khi dạng nhận giá trị âm trên một không gian con có số chiều $N$. Thế Coulomb có vô hạn trạng thái liên kết, một giếng yếu trong một chiều có một trạng thái, và một thế yếu với giá trị tuyệt đối không quá $c/|x|^2$ trong ba chiều không có trạng thái nào.

::: theorem thm:mmax-coulomb-infinite (Hiđrô có vô hạn trạng thái liên kết)
Toán tử $H = -\Delta - 1/|x|$ trên $H^2(\mathbb{R}^3)$ có vô hạn trị riêng âm, và chúng tụ lại tại $0$.
:::

::: proof
Cố định một hàm thực $\varphi \in C_c^\infty(\mathbb{R}^3)$ có giá trong $\{ 1 < |x| < 2 \}$ và $\lVert \varphi \rVert = 1$, và đặt $a = \lVert \nabla \varphi \rVert^2$ và $b = \int \varphi^2 / |x| \, dx > 0$. Với $R > 0$, đặt $\varphi_R(x) = R^{-3/2} \varphi(x / R)$. Khi đó $\lVert \varphi_R \rVert = 1$, giá của $\varphi_R$ nằm trong $\{ R < |x| < 2R \}$, và phép đổi biến $x = R y$ cho
$$ \langle \varphi_R, H \varphi_R \rangle = \frac{a}{R^2} - \frac{b}{R} \le -\frac{b}{2R} \qquad \text{với } R \ge \frac{2a}{b} . $$
Đặt $R_0 = 2a/b$ và $R_k = 2^k R_0$. Các giá của $\varphi_{R_0}, \varphi_{R_1}, \ldots$ rời nhau, và $H \varphi_{R_k}$ bằng $0$ bên ngoài giá của $\varphi_{R_k}$, vì $H$ tác động qua các đạo hàm và phép nhân. Vậy với $u = \sum_{k < N} c_k \varphi_{R_k}$,
$$ \langle u, H u \rangle = \sum_{k < N} |c_k|^2 \langle \varphi_{R_k}, H \varphi_{R_k} \rangle \le -\frac{b}{2 R_{N-1}} \lVert u \rVert^2 . $$
Không gian sinh bởi $\varphi_{R_0}, \ldots, \varphi_{R_{N-1}}$ nằm trong $D(H) \subset Q(H)$ và có số chiều $N$, nên @lem:mmax-glazman cho $N(0, H) \ge N$ với mọi $N$. Theo @ex:essp-hydrogen và @thm:essp-schrodinger, $\sigma_{ess}(H) = [0, \infty)$ và phổ ở dưới $0$ gồm các trị riêng có bội hữu hạn, chỉ có thể tụ lại tại $0$. Vì $\operatorname{ran} E((-\infty, 0))$ có số chiều vô hạn nên có vô hạn trị riêng như thế, và chúng tụ lại tại $0$.
:::

Chứng minh trên còn cho một kết quả mạnh hơn: $N(-b/(4R_{N-1}), H) \ge N$, nên $N(-E, H)$ tăng ít nhất như $\log(1/E)$ khi $E \to 0$. Các trị riêng đúng $-1/(4n^2)$ của @ex:essp-hydrogen, được tìm ra ở Chương 10, có bội $n^2$, nên số trị riêng tăng nhanh hơn nhiều, cỡ $E^{-3/2}$. Lập luận này dùng được vì ở các thang lớn thế năng $b/R$ thắng động năng $a/R^2$ (@fig:mmax-coulomb); một thế giảm nhanh hơn $1/|x|^2$ thì thua ở đó.

::: figure fig:mmax-coulomb {fig=n12-mmax-coulomb width=0.95}
(a) Các biên dạng theo bán kính của các hàm thử $\varphi_R$ ở các thang $R = 1, 2, 4, 8$, mỗi hàm có giá trong $R < |x| < 2R$, nên các giá rời nhau. (b) $R/b$ nhân với năng lượng $a/R^2 - b/R$, tức là $R_0/(2R) - 1$, theo $R$ trên thang lôgarit. Giá trị này âm ngay khi $R > a/b$, và không quá $-\frac12$ ở các thang $R_k = 2^k R_0$ của chứng minh (các chấm).
:::

Trong một chiều, mọi giếng hút đều có trạng thái liên kết, dù yếu đến đâu. Cho $V$ thực và bị chặn với $\int (1 + |x|) |V| \, dx < \infty$ và $c = -\int V \, dx > 0$, và đặt $H_\lambda = -\frac{d^2}{dx^2} + \lambda V$ với $\lambda > 0$. Theo @thm:essp-schrodinger, $H_\lambda$ tự liên hợp trên $H^2(\mathbb{R})$ với $\sigma_{ess}(H_\lambda) = [0, \infty)$. Dạng của nó là $q_\lambda(u) = \lVert u' \rVert^2 + \lambda \int V |u|^2 \, dx$ trên $H^1(\mathbb{R})$: tổng dạng $-\frac{d^2}{dx^2} \dotplus \lambda V$ của @thm:krel-klmn có dạng này và là một mở rộng của $H_\lambda$ (phần 4 của @thm:qfrm-representation), nên nó chính là $H_\lambda$. Viết $M_0 = \int |V| \, dx$ và $M_1 = \int |x| |V| \, dx$, cả hai đều hữu hạn.

::: proposition prop:mmax-weak-coupling (Ghép yếu trong một chiều)
Với mọi $\lambda > 0$, toán tử $H_\lambda$ có một trị riêng âm, và trị riêng nhỏ nhất của nó thỏa mãn
$$ E(\lambda) = -\frac{\lambda^2}{4} \Big( \int V \, dx \Big)^2 + O(\lambda^3) \qquad \text{khi } \lambda \to 0 . $$ {#eq:mmax-weak-coupling}
:::

::: proof
*Cận trên.* Cho $u(x) = e^{-\varepsilon |x|}$ với $\varepsilon > 0$. Khi đó $\lVert u \rVert^2 = 1/\varepsilon$ và $\lVert u' \rVert^2 = \varepsilon$, và vì $0 \le 1 - e^{-2\varepsilon |x|} \le 2\varepsilon |x|$ nên $\int V e^{-2\varepsilon |x|} \, dx = -c - \int V (1 - e^{-2\varepsilon |x|}) \, dx \le -c + 2\varepsilon M_1$. Vậy
$$ \frac{q_\lambda(u)}{\lVert u \rVert^2} \le \varepsilon^2 - \lambda c \varepsilon + 2 \lambda M_1 \varepsilon^2 . $$
Với $\varepsilon$ nhỏ, vế phải âm, nên $\mu_1(H_\lambda) < 0$, và theo @thm:mmax-min-max nó là một trị riêng $E(\lambda) = -\kappa^2$ với $\kappa > 0$. Cách chọn $\varepsilon = \lambda c / 2$ cho $E(\lambda) \le -\frac{\lambda^2 c^2}{4} + \frac{\lambda^3 c^2 M_1}{2}$.

*Một phương trình tích phân.* Cho $u \in H^2(\mathbb{R})$ là một hàm riêng ứng với $E(\lambda) = -\kappa^2$, nên $-u'' + \kappa^2 u = -\lambda V u$, trong đó $Vu \in L^1 \cap L^2$. Theo @ex:ftr-four và một phép đổi tỉ lệ, $G_\kappa(x) = e^{-\kappa |x|} / (2\kappa)$ có $\hat G_\kappa(\xi) = 1/(\kappa^2 + 4\pi^2 \xi^2)$. Biến đổi Fourier của phương trình là $(\kappa^2 + 4\pi^2 \xi^2) \hat u = -\lambda \widehat{Vu}$, nên $\hat u = -\lambda \hat G_\kappa \widehat{Vu}$, và theo @thm:ftr-convolution đây là biến đổi Fourier của $-\lambda G_\kappa * (Vu)$. Cả hai vế thuộc $L^2$, nên theo @thm:plch-plancherel, với $\rho = \lambda / (2\kappa)$,
$$ u(x) = -\rho \int e^{-\kappa |x - y|} V(y) u(y) \, dy $$ {#eq:mmax-integral-equation}
với hầu khắp $x$, và với mọi $x$ sau khi sửa $u$ trên một tập có độ đo không.

*Cận dưới.* Đặt $m = \int |V| |u| \, dy$, số này dương vì nếu không thì $Vu = 0$ và $u = 0$ theo @eq:mmax-integral-equation, và đặt $s = \int V u \, dy$. Theo @eq:mmax-integral-equation, $|u| \le \rho m$; nhân với $|V|$ rồi lấy tích phân thì được $m \le \rho m M_0$, nên $\kappa \le \lambda M_0 / 2$. Nếu $\lambda M_1 \le \frac14$ thì cận trên cho $\kappa^2 \ge \frac{\lambda^2 c^2}{8}$, nên $\kappa \ge \lambda c / 3$ và $\rho \le 2/c$. Viết $e^{-\kappa |x - y|} = 1 - r(x, y)$ với $0 \le r \le \kappa (|x| + |y|)$. Vì $\rho \kappa = \lambda / 2$ và $\int |y| |V| |u| \, dy \le \rho m M_1$ nên
$$ | u(x) + \rho s | \le \frac{\lambda m}{2} \big( |x| + \rho M_1 \big) . $$
Nhân với $V$ rồi lấy tích phân, dùng $\int V \, dx = -c$, và sau đó nhân với $|V|$ rồi lấy tích phân:
$$ | s - \rho c s | \le \frac{\lambda m M_1}{2} (1 + \rho M_0) , \qquad m \le \rho |s| M_0 + \frac{\lambda m M_1}{2} (1 + \rho M_0) . $$
Với $\lambda$ nhỏ đến mức còn có $\lambda M_1 (1 + 2 M_0 / c) \le 1$, bất đẳng thức thứ hai cho $m \le 2 \rho |s| M_0$, nên $s \ne 0$, và bất đẳng thức thứ nhất cho $|1 - \rho c| \le \lambda \rho M_0 M_1 (1 + \rho M_0) \le C \lambda$ với $C = \frac{2}{c} M_0 M_1 (1 + \frac{2 M_0}{c})$. Vậy $\frac{\lambda c}{2 \kappa} = 1 + O(\lambda)$, tức là $\kappa = \frac{\lambda c}{2} (1 + O(\lambda))$, và $E(\lambda) = -\kappa^2 = -\frac{\lambda^2 c^2}{4} (1 + O(\lambda))$.
:::

Khi $\lambda$ nhỏ, thế $\lambda V$ tác động như tương tác điểm $-\lambda c \, \delta$, và @eq:mmax-weak-coupling là trạng thái liên kết $-\alpha^2/4$ của @ex:krel-delta-bound-state với $\alpha = -\lambda c$. Trị riêng có bậc $\lambda^2$, không phải $\lambda$, vì $0$ không phải là một trị riêng của $H_0$ và lý thuyết nhiễu loạn bậc nhất không áp dụng được. @fig:mmax-weak-coupling so sánh hai giá trị cho một giếng vuông.

::: figure fig:mmax-weak-coupling {fig=n12-mmax-weak-coupling width=0.95}
(a) Giếng vuông $V = -\mathbf{1}_{(-1, 1)}$, với $\int V = -2$, và trạng thái liên kết chẵn của $-\frac{d^2}{dx^2} + \lambda V$ với $\lambda = 0.5$. (b) Trị riêng $E(\lambda) = -\kappa^2$, tính từ $k \tan k = \kappa$ và $k^2 + \kappa^2 = \lambda$, theo $\lambda \in [0, 1]$, cùng với giá trị ghép yếu $-\lambda^2$ (nét đứt).
:::

Trong ba chiều, một thế yếu không nhất thiết có trạng thái liên kết. Cho $V$ thực và $|V(x)| \le c / |x|^2$, và cho $\lambda c < \frac14$. Theo @thm:krel-hardy với $n = 3$, $\lambda \int |V| |u|^2 \, dx \le 4 \lambda c \lVert \nabla u \rVert^2$ với $u \in H^1(\mathbb{R}^3)$. Vậy @thm:krel-klmn định nghĩa $H = -\Delta \dotplus \lambda V$ với miền xác định của dạng là $H^1(\mathbb{R}^3)$, và dạng của nó thỏa mãn
$$ q(u) \ge (1 - 4 \lambda c) \lVert \nabla u \rVert^2 \ge 0 . $$
Theo @thm:mmax-min-max, $\inf \sigma(H) = \mu_1(H) \ge 0$, và $H$ không có trị riêng âm nào. Trái lại, trong một chiều và hai chiều, mọi giếng hút đều có trạng thái liên kết (@exr:mmax-two-dimensions).

::: check chk:mmax-bound-states
1. Trong chứng minh của @thm:mmax-coulomb-infinite, vì sao không thể lấy các hàm thử $\varphi_{R_k}$ có giá chồng lên nhau mà vẫn giữ cùng ước lượng ấy?
2. Với $V = -\mathbf{1}_{(-1, 1)}$, @eq:mmax-weak-coupling dự đoán $E(0.01)$ bằng bao nhiêu?
:::
