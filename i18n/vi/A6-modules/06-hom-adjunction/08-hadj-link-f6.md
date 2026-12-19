---
title: Phạm trù và hàm tử
source: content/A6-modules/06-hom-adjunction/08-hadj-link-f6.md
source_hash: "4b833da5"
translator: agent
reviewed_by: ""
---

## Hàm tử liên hợp {#sec:hadj-f6-link link=F6}

Mục tùy chọn này nối với F6. Theo ngôn ngữ của F6, $\operatorname{Hom}_R(M, -)$ và $\operatorname{Hom}_R(-, N)$ là các [[hom-functor|hàm tử Hom]] của phạm trù các $R$-môđun trái (@def:fnt-hom-functors). Các quy tắc cho $u^*$ và $v_*$ trong @sec:hadj-hom nói rằng chúng là các hàm tử, và @thm:hadj-left-exact nói rằng chúng khớp trái. Quy tắc trong phần 1 của @prop:hadj-double-dual nói rằng $\mathrm{ev}$ là một phép biến đổi tự nhiên (@def:fnt-natural), như @thm:fnt-double-dual nói cho các không gian vectơ.

Một phép liên hợp giữa hai hàm tử $F$ và $G$ là một họ các song ánh $\operatorname{Hom}(FX, Y) \cong \operatorname{Hom}(X, GY)$, tự nhiên theo $X$ và theo $Y$. Khi đó $F$ là liên hợp trái và $G$ là liên hợp phải. @thm:hadj-adjunction nói rằng $M \otimes_R -$ là một liên hợp trái của $\operatorname{Hom}_S(M, -)$, và phần 3 của định lý đó là tính tự nhiên. @thm:hadj-scalars nói rằng mở rộng vô hướng là một liên hợp trái của thu hẹp vô hướng, và @prop:hadj-frobenius-reciprocity nói điều tương tự cho phép cảm sinh.

Chứng minh của @prop:hadj-left-adjoint chỉ dùng các song ánh và tính tự nhiên của chúng. Vậy nó cho thấy mọi liên hợp trái đều bảo toàn đối hạt nhân và tổng trực tiếp. F6 nói rằng các liên hợp trái bảo toàn đối giới hạn và các liên hợp phải bảo toàn giới hạn, và hạt nhân và tích là các giới hạn. Phần 2 của @prop:hadj-left-adjoint là dạng của @cor:yon-iso với các mũi tên đảo chiều. Cùng lập luận đó cho thấy một liên hợp trái của một hàm tử là duy nhất sai khác một đẳng cấu (@exr:hadj-kan1958).
