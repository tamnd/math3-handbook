---
title: "Định lý Goldie"
source: content/A18-noncommutative-rings/04-goldie-theorem/index.md
source_hash: "de71e381"
translator: agent
reviewed_by: ""
---

Mỗi ma trận trên $\mathbb{Q}$ là một ma trận trên $\mathbb{Z}$ chia cho một số nguyên. Vậy $M_2(\mathbb{Z})$ nằm trong vành đơn Artin $M_2(\mathbb{Q})$ như $\mathbb{Z}$ nằm trong $\mathbb{Q}$. Định lý Goldie cho biết những vành nào nằm theo cách này trong một vành nửa đơn, với các phần tử chính quy làm mẫu số. Câu trả lời là các vành nửa nguyên tố thỏa hai điều kiện hữu hạn: không có tổng trực tiếp vô hạn nào của các iđêan trái khác không, và điều kiện dây chuyền tăng trên các linh hóa tử trái. Mọi vành nửa nguyên tố Noether trái thỏa cả hai điều kiện. Nếu vành là nguyên tố, thì vành các thương là một vành ma trận trên một vành chia. @fig:gold-opening cho thấy ví dụ đầu tiên.

::: figure fig:gold-opening {fig=a18-gold-opening width=0.9}
Bên trái: các bao hàm $\mathbb{Z} \subseteq \mathbb{Q}$ và $M_2(\mathbb{Z}) \subseteq M_2(\mathbb{Q})$, với các thương $n^{-1} a$ và $n^{-1} A$. Bên phải: một ma trận hữu tỉ được viết thành $6^{-1}$ nhân với một ma trận trên $\mathbb{Z}$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- kiểm tra một môđun con có cốt yếu hay không, và tính chiều đều (uniform dimension) của các môđun trên $\mathbb{Z}$, trên các vành ma trận và trên các vành tam giác;
- quyết định một vành có Goldie trái hay không, và chỉ ra rằng iđêan suy biến trái (left singular ideal) của một vành như vậy là nil;
- tìm một phần tử chính quy trong một iđêan trái cốt yếu của một vành nửa nguyên tố Goldie trái;
- chứng minh định lý Goldie, và tính vành các thương của $M_2(\mathbb{Z})$, của $\mathbb{Z}[C_2]$ và của $\mathbb{Z}[C_3]$;
- mô tả vành các thương của một vành Noether nguyên tố hoặc nửa nguyên tố bằng các ma trận trên các vành chia và bằng các iđêan nguyên tố tối tiểu của vành.

## Kiến thức cần có

Từ A6, bạn cần [[submodule|môđun con]], [[module-direct-sum|tổng trực tiếp]] và [[semisimple-module|môđun nửa đơn]] (@thm:ssm-equivalent, @def:ssm-semisimple-ring), [[artin-wedderburn-theorem|định lý Artin-Wedderburn]] (@thm:artw-wedderburn, @thm:artw-artin-wedderburn), [[module-length|độ dài]] (@thm:flen-jordan-holder), các điều kiện dây chuyền bên trái (@def:flen-left-artinian) và [[opposite-ring|vành đối]] (@def:lmod-opposite-ring). Từ A2, bạn cần [[zorns-lemma|bổ đề Zorn]] (@thm:fld-zorn). Từ Chương 2, bạn cần [[left-denominator-set|tập mẫu số trái]] và [[ring-of-left-fractions|vành các thương trái]] (@def:oreq-denominator-set, @def:oreq-left-fractions, @thm:oreq-localization, @prop:oreq-common-denominator, @prop:oreq-ideals). Từ Chương 3, bạn cần [[prime-ring|vành nguyên tố]] và [[semiprime-ring|vành nửa nguyên tố]] (@prop:prsr-semiprime), bổ đề Utumi (@lem:prsr-utumi) và các iđêan nguyên tố tối tiểu (@thm:prsr-minimal-primes).
