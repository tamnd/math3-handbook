---
title: "Bước đầu về phép nhân phức"
source: content/T4-elliptic-curves/10-complex-multiplication/index.md
source_hash: "3a073d22"
translator: agent
reviewed_by: ""
---

Dàn vuông $\mathbb{Z}[i]$ được phép nhân với $i$, một phép quay một phần tư vòng, mang vào chính nó. Dàn tam giác $\mathbb{Z}[\omega]$, với $\omega = (-1 + \sqrt{-3})/2$, được $\omega$, một phép quay một phần ba vòng, mang vào chính nó (@fig:cmul-opening). Một dàn điển hình không có đối xứng như vậy.

::: figure fig:cmul-opening {fig=t4-cmul-opening width=0.95}
Trái: 21 điểm của $\mathbb{Z}[i]$ trong đĩa $|z| \le 2.3$, và phép quay một phần tư vòng $z \mapsto iz$ đưa điểm $2 + i$ tới $-1 + 2i$. Phải: 19 điểm của $\mathbb{Z}[\omega]$ trong cùng đĩa đó, và phép quay $z \mapsto \omega z$ một góc $120$ độ đưa $2$ tới $2\omega$.
:::

Theo Chương 8, hai dàn này là các đường cong $y^2 = x^3 - x$ và $y^2 = x^3 + 1$ trên $\mathbb{C}$, và các phép quay là các tự đồng cấu nằm ngoài $\mathbb{Z}$. Các đường cong có những tự đồng cấu bổ sung như vậy là các đường cong có phép nhân phức. Dàn của chúng là $\mathbb{Z} + \mathbb{Z}\tau$ với $\tau$ là nghiệm của một phương trình bậc hai, và vành tự đồng cấu của chúng là các vành bậc hai ảo.

Số lớp $h(D)$ của Gauss, được định nghĩa qua các dạng toàn phương hai biến, đếm các dàn có một vành bậc hai ảo cho trước. Các giá trị $j(\tau)$ là các số nguyên đại số bậc $h(D)$, và chúng hữu tỉ với đúng 13 vành bậc hai ảo. Một trong số đó giải thích vì sao $e^{\pi\sqrt{163}}$ cách một số nguyên không quá $10^{-12}$. Trên $\mathbb{F}_p$, phép nhân phức chứng minh công thức của Gauss cho số điểm của $y^2 = x^3 - x$.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm vành tự đồng cấu của một dàn, và xác định một đường cong trên $\mathbb{C}$ có phép nhân phức hay không;
- tính biệt thức và chuẩn dẫn của một vành bậc hai ảo;
- rút gọn một dạng toàn phương hai biến xác định dương, liệt kê các dạng rút gọn của một biệt thức, và tìm số lớp;
- tính $j(\tau)$ với $\tau$ bậc hai ảo bằng chuỗi $q$, và tính đa thức lớp Hilbert của một biệt thức nhỏ;
- đếm số điểm của $y^2 = x^3 - x$ và $y^2 = x^3 + 1$ trên $\mathbb{F}_p$ từ một phân tích của $p$.

## Kiến thức cần có

Từ Chương 2 bạn cần [[j-invariant-weierstrass|bất biến j của phương trình Weierstrass]] (@def:glaw-j-invariant) và @thm:glaw-j-classifies. Từ Chương 6 bạn cần [[frobenius-endomorphism|tự đồng cấu Frobenius]] (@def:ecff-frobenius), [[trace-of-frobenius|vết Frobenius]] (@def:ecff-trace), chặn Hasse (@thm:ecff-hasse) và các [[supersingular-curve|đường cong eliptic siêu kỳ dị]] (@def:ecff-supersingular). Từ Chương 8 bạn cần [[homothetic-lattices|các dàn vị tự]] (@def:ctor-homothetic), @thm:ctor-j-agree và các ánh xạ giữa các mặt xuyến (@thm:ctor-maps). Từ Chương 9 bạn cần [[curve-endomorphism-ring|vành tự đồng cấu của một đường cong eliptic]] (@def:isog-endomorphism-ring) và sự phân loại của nó (@thm:isog-endomorphism-classification).

Từ N5, Chương 13, bạn cần [[modular-group|nhóm modula]] (@def:ell-modular-group), miền cơ bản của nó (@prop:ell-fundamental-domain) và [[j-invariant|bất biến modula]] (@def:ell-j-invariant). Từ A4 bạn cần [[quadratic-integer-ring|vành số nguyên bậc hai]] (@def:idom-quadratic-ring) và [[ideal|iđêan]] (@def:rng-ideal). Từ T1 bạn cần [[gaussian-integer|số nguyên Gauss]] (@def:sqs-gaussian-integer) và phép đếm số cách biểu diễn thành tổng hai bình phương (@prop:sqs-r2). Từ A1 bạn cần [[quadratic-form|dạng toàn phương]].
