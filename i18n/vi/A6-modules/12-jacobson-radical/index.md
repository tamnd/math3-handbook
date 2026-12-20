---
title: Căn Jacobson và bổ đề Nakayama
source: content/A6-modules/12-jacobson-radical/index.md
source_hash: "82240127"
translator: agent
reviewed_by: ""
---

Vành $T_3(k)$ các ma trận tam giác trên cấp $3 \times 3$ trên một trường $k$ là vành Artin, và nó không nửa đơn. Các ma trận tam giác trên ngặt của nó tạo thành một iđêan hai phía $J$ với $J^3 = 0$. Bỏ $J$ đi, phần còn lại là đường chéo: $T_3(k)/J \cong k \times k \times k$, một vành nửa đơn (@fig:jrad-opening). Vậy $T_3(k)$ là một vành nửa đơn có một tầng lũy linh phủ lên trên. Chương này chỉ ra rằng mỗi vành $R$ có một iđêan như vậy, căn Jacobson $J(R)$. Đó là phần của $R$ mà mọi môđun đơn đều bỏ qua. Với một vành Artin trái, $J(R)$ lũy linh và $R/J(R)$ nửa đơn, nên Chương 11 mô tả thương này.

::: figure fig:jrad-opening {fig=a6-jrad-opening width=0.85}
Trái: một ma trận của $T_3(k)$. Ba phần tử phía trên đường chéo, tô màu nhấn, tạo thành căn $J$. Phải: thương $T_3(k)/J$ giữ lại ba phần tử trên đường chéo, và nó là tích $k \times k \times k$.
:::

Căn cũng cho bổ đề Nakayama: một môđun hữu hạn sinh $M$ với $J(R) M = M$ thì bằng $0$. Đó là một phát biểu ngắn với nhiều ứng dụng. Các phần tử sinh của $M/J(R)M$ nâng lên thành các phần tử sinh của $M$, và trên một vành địa phương, mọi tập sinh tối tiểu đều có cùng số phần tử.

## Mục tiêu

Sau chương này, bạn có thể:

- tính căn Jacobson của $\mathbb{Z}/n$, của các vành địa phương, của $T_n(k)$ và của các đại số nhóm $\mathbb{F}_p[C_n]$;
- xác định một phần tử có nằm trong $J(R)$ hay không bằng phép kiểm tra $1 - rx$ là phần tử khả nghịch;
- chứng minh và dùng bổ đề Nakayama, và tìm các tập sinh tối tiểu trên một vành địa phương;
- chứng minh rằng căn của một vành Artin trái là lũy linh với thương nửa đơn, và một vành Artin trái là vành Noether trái;
- nâng các lũy đẳng modulo một iđêan lũy linh bằng bước $a \mapsto 3a^2 - 2a^3$, và tìm các môđun không phân tích được chính của một đại số nhỏ.

## Kiến thức cần có

Bạn cần [[simple-module|các môđun đơn]] (@def:ssm-simple-module, @prop:ssm-simple-cyclic, @cor:ssm-simple-quotient) và [[semisimple-ring|các vành nửa đơn]] (@def:ssm-semisimple-ring, @thm:ssm-ring-modules) từ Chương 10, và tiêu chuẩn @thm:artw-no-nilpotent từ Chương 11. Từ Chương 9, bạn cần [[artinian-module|các môđun Artin]] và vành Artin (@def:flen-artinian-module, @def:flen-left-artinian), độ dài (@def:flen-length, @thm:flen-finite-length) và [[local-ring|các vành địa phương]] (@def:flen-local-ring, @prop:flen-local-ideal). Mục 12.3 dùng [[projective-module|các môđun xạ ảnh]] (@def:proj-projective, @thm:proj-equivalent). Từ A4, bạn cần [[maximal-ideal|các iđêan tối đại]] (@def:rquo-maximal-ideal), [[nilpotent-element|các phần tử lũy linh]] và [[idempotent-element|các phần tử lũy đẳng]] (@def:rng-nilpotent, @def:rng-idempotent) và định lý phần dư Trung Hoa (@thm:rcrt-crt).
