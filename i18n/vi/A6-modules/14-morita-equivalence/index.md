---
title: Tương đương Morita
source: content/A6-modules/14-morita-equivalence/index.md
source_hash: "e687b640"
translator: agent
reviewed_by: ""
---

Một môđun trên $M_2(k)$ là một cặp vectơ trên $k$ được các ma trận di chuyển, và một môđun trên $k$ là một không gian vectơ. Hai phạm trù môđun này trông như nhau: các môđun con, các môđun đơn và các môđun xạ ảnh tương ứng với nhau, còn các môđun tự do thì không (@fig:mrt-opening). Các vành có cùng phạm trù môđun là tương đương Morita với nhau, và định lý Morita tìm ra tất cả các vành đó từ một môđun duy nhất, một môđun sinh xạ ảnh.

::: figure fig:mrt-opening {fig=a6-mrt-opening width=0.85}
Phép tương đương giữa các môđun trên $k$ và các môđun trên $M_2(k)$. Một không gian vectơ $M$ đi tới môđun cột $M^2$, và một môđun $N$ đi ngược về $E_{11}N$. Các hàng cho thấy $k$, $k^2$ và $k^3$ cùng số chiều của các ảnh của chúng, $2$, $4$ và $6$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- viết mỗi môđun trên $M_n(R)$ dưới dạng $M^n$ với một $R$-môđun $M$, và cho các môđun con của chúng tương ứng với nhau;
- xác định những tính chất nào của môđun được một phép tương đương bảo toàn, và chỉ ra rằng tính tự do không nằm trong số đó;
- tìm các môđun sinh xạ ảnh, các lũy đẳng đầy đủ và các vành góc $eRe$;
- chứng minh định lý Morita cho một môđun sinh xạ ảnh, và liệt kê các vành tương đương Morita với một vành nửa đơn;
- chỉ ra rằng tâm và các iđêan là bất biến Morita, và tìm vành cơ bản của một vành Artin trái.

## Kiến thức cần có

Bạn cần các lũy đẳng, các song môđun và các vành tự đồng cấu từ Chương 1 (@thm:lmod-end-of-r, @thm:lmod-end-free, @def:lmod-bimodule) và bổ đề năm từ Chương 2 (@thm:exsq-five). Bạn cần [[projective-module|các môđun xạ ảnh]] từ Chương 3 (@prop:proj-columns), [[tensor-product-modules|các tích tensor]] và [[tensor-hom-adjunction|phép liên hợp tensor-Hom]] từ Chương 5 và 6 (@thm:tnsm-right-exact, @thm:hadj-adjunction), và từ Chương 9 đến 13 cần @thm:flen-krull-schmidt, @thm:ssm-end-isotypic, @thm:artw-matrix-simple, @def:jrad-principal-indecomposable và @def:csa-brauer-equivalence. Từ F6, bạn cần các hàm tử và các đẳng cấu tự nhiên (@def:eqv-equivalence).
