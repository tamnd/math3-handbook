---
title: Đường cong trên trường hữu hạn và chặn Hasse
source: content/T4-elliptic-curves/06-curves-finite-fields/index.md
source_hash: "787aa0a4"
translator: agent
reviewed_by: ""
---

Trên trường $\mathbb{F}_{101}$, đường cong $y^2 = x^3 + x + 1$ có 104 điểm afin và điểm $O$, tức tổng cộng 105 điểm (@fig:ecff-opening). Chọn $x$ ngẫu nhiên thì khoảng một nửa số lần $x^3 + x + 1$ là một số chính phương, và khi đó ta được hai điểm. Vậy ta dự đoán có khoảng $p + 1$ điểm trên $\mathbb{F}_p$, và 105 gần với $102$.

::: figure fig:ecff-opening {fig=t4-ecff-opening width=0.8}
104 điểm afin của $y^2 = x^3 + x + 1$ trên $\mathbb{F}_{101}$, vẽ trong lưới $0 \le x, y \le 100$. Hình đối xứng qua đường thẳng $y = 50.5$, vì $(x, y)$ và $(x, 101 - y)$ cùng nằm trên đường cong. Điểm $(0, 1)$ được đánh dấu.
:::

Gần đến mức nào? Năm 1933, Helmut Hasse chứng minh rằng sai số không vượt quá $2\sqrt{p}$. Ở đây $2\sqrt{101} \approx 20.1$ và sai số là 3. Emil Artin đã đoán ra chặn này trong luận án năm 1924 của ông, từ nhiều ví dụ. Chứng minh dùng ánh xạ $(x, y) \mapsto (x^p, y^p)$ trên các điểm lấy tọa độ trong bao đóng đại số. Nó là một đồng cấu của nhóm, và các điểm trên $\mathbb{F}_p$ chính là các điểm mà nó giữ cố định.

Cũng ánh xạ đó cho ta số điểm trên mọi mở rộng $\mathbb{F}_{p^n}$ từ một con số duy nhất $p + 1 - \#E(\mathbb{F}_p)$. Nó làm cho hàm zeta của đường cong là một hàm hữu tỉ, và chặn Hasse trở thành bản tương tự của giả thuyết Riemann. Chương này cũng tìm ra hình dạng của nhóm: một tích của nhiều nhất hai nhóm cyclic.

## Mục tiêu

Sau chương này, bạn có thể:

- đếm các điểm của một đường cong trên $\mathbb{F}_p$ bằng ký hiệu Legendre;
- chứng minh rằng ánh xạ Frobenius là một đồng cấu có tập điểm bất động là $E(\mathbb{F}_q)$;
- chứng minh chặn Hasse từ bậc của $\varphi - 1$, tạm thừa nhận các sự kiện về bậc của Chương 9;
- tìm cấp của một điểm bằng các bước nhỏ và bước lớn trong khoảng Hasse;
- quyết định một đường cong có siêu kỳ dị hay không, và chứng minh điều đó cho $y^2 = x^3 - x$ và $y^2 = x^3 + 1$;
- tính $\#E(\mathbb{F}_{p^n})$ và hàm zeta từ $\#E(\mathbb{F}_p)$.

## Kiến thức cần có

Từ Chương 2, bạn cần [[elliptic-curve-field|đường cong eliptic trên một trường]] (@def:glaw-elliptic-curve), luật nhóm (@thm:glaw-group-law) và các công thức cộng (@prop:glaw-formulas). Từ Chương 3, bạn cần nhóm con xoắn $E[n]$ (@def:tors-torsion-point) và phép rút gọn modulo $p$ (@def:tors-reduction). Từ A5, bạn cần [[frobenius-automorphism|tự đẳng cấu Frobenius]] (@def:ffld-frobenius) và các trường con của bao đóng đại số của $\mathbb{F}_p$ (@prop:aclo-fpbar). Từ A3, bạn cần các nhóm abel hữu hạn (@thm:fab-structure). Từ T1, bạn cần [[legendre-symbol|ký hiệu Legendre]] (@def:qres-legendre, @thm:qres-euler-criterion) và [[baby-step-giant-step|phương pháp bước nhỏ bước lớn]] (@alg:ord-bsgs).
