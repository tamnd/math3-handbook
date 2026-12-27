---
title: "Phương trình Fredholm và định thức Fredholm"
source: content/N24-integral-equations/02-fredholm-determinant/index.md
source_hash: "82e6cb2f"
translator: agent
reviewed_by: ""
---

Một hệ gồm $n$ phương trình tuyến tính với $n$ ẩn có một con số, định thức của nó, cho biết hệ có đúng một nghiệm hay không. Một phương trình tích phân $u - \lambda K u = g$ giống như một hệ có vô hạn ẩn, là các giá trị $u(x)$. Ta thay tích phân bằng một tổng và được một hệ hữu hạn. Khi số các số hạng tăng, định thức của các hệ này có một giới hạn, và năm 1903 Ivar Fredholm đã viết ra một chuỗi cho giới hạn ấy. Giới hạn là một hàm $D(\lambda)$ chỉnh hình trên cả mặt phẳng, và các không điểm của hàm này là các giá trị $\lambda$ sao cho phương trình với $g = 0$ có một nghiệm $u \ne 0$.

::: figure fig:fdet-sine {fig=n24-fdet-sine width=0.82}
Hàm $D(\lambda) = \frac{\sin \sqrt\lambda}{\sqrt\lambda}$ với $-4 \le \lambda \le 100$. Đây là định thức của nhân $\min(x, y) - xy$ trên $[0, 1]$. Trong hình, các không điểm của hàm là $\pi^2, 4\pi^2, 9\pi^2$. Trong khoảng này, phương trình $-u'' = \lambda u$ với $u(0) = u(1) = 0$ có một nghiệm $u \ne 0$ khi và chỉ khi $\lambda$ là một trong ba số ấy.
:::

Với các nhân có hạng hữu hạn, định thức là một đa thức. Với các nhân như $|x - y|^{-\alpha}$, một định lý đếm các nghiệm mà không cần định thức nào. Sau đó ta xây dựng $D(\lambda)$, tìm nghiệm dưới dạng một thương như trong quy tắc Cramer, và chỉ ra rằng $D$ còn cho biết bội của mỗi trị riêng. Khi đó công thức tích cho các hàm nguyên của N5 biến các tích phân của nhân thành các tổng trên các trị riêng.

Chuỗi cho $D(\lambda)$ cần các giá trị $k(x, x)$ trên đường chéo. Một toán tử trên một không gian Hilbert không có đường chéo. Hai mục cuối định nghĩa hai định thức chỉ cần đến toán tử.

## Mục tiêu

Sau chương này bạn có thể:

- giải một phương trình tích phân với nhân suy biến, và tìm các giá trị đặc trưng của nhân ấy từ một ma trận;
- dùng phương trình chuyển vị để quyết định một phương trình với nhân kỳ dị yếu có nghiệm hay không;
- tính $D(\lambda)$ từ chuỗi, từ một giới hạn của các ma trận và từ các trị riêng, và chặn sự tăng trưởng của $D$;
- viết nghiệm của $u - \lambda K u = g$ thành thương của hai hàm nguyên của $\lambda$;
- đọc bội của một trị riêng từ cấp của một không điểm của $D$;
- tính các tổng như $\sum \mu_j^n$ trên mọi trị riêng từ các tích phân của nhân, và nói được khi nào có thể lấy $n = 1$;
- dùng định thức của toán tử đồng nhất cộng một tích của hai toán tử Hilbert-Schmidt, cùng với quy tắc tích và đạo hàm của định thức ấy.

## Kiến thức cần có

Từ N7 bạn cần các toán tử compact và định lý luân phiên cho chúng (@prop:fred-ideal, @thm:fred-riesz, @prop:fred-chains, @thm:fred-alternative, @prop:fred-solvability, @thm:fred-spectrum). Bạn cũng cần phép thử Schur (@prop:bop-schur), định lý Riesz-Fréchet (@thm:hilb-riesz-frechet), và các toán tử Hilbert-Schmidt cùng với nhân của chúng (@def:cst-hilbert-schmidt, @prop:cst-hs-compact, @thm:cst-hilbert-schmidt-kernel). Trong một không gian Hilbert, tích trong $\langle x, y \rangle$ tuyến tính theo $y$ và tuyến tính liên hợp theo $x$.

Từ N5 bạn cần các ước lượng Cauchy (@thm:cif-estimates), giới hạn của các hàm chỉnh hình (@thm:cif-weierstrass), cấp của một hàm nguyên và định lý Hadamard về tích (@def:ent-order, @thm:ent-hadamard).

Từ N3 bạn cần định lý Arzelà-Ascoli và định lý Stone-Weierstrass (@thm:asc-arzela-ascoli, @cor:sw-several-variables). Từ A1 và A2 bạn cần định thức, các hệ số của đa thức đặc trưng (@prop:eig-charpoly-coefficients), quá trình Gram-Schmidt và dạng Schur (@alg:cip-gram-schmidt, @thm:spec-schur).

Các hàm nhận giá trị phức, và $\log$ là lôgarit tự nhiên. Chữ $\lambda$ là thừa số đứng trước $K$, còn $\mu$ là một trị riêng của $K$.
