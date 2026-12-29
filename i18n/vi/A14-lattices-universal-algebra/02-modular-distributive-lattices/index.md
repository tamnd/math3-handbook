---
title: "Dàn môđula và dàn phân phối"
source: content/A14-lattices-universal-algebra/02-modular-distributive-lattices/index.md
source_hash: "0718024f"
translator: agent
reviewed_by: ""
---

Trong dàn các tập con của một tập, phép giao phân phối đối với phép hội. Trong dàn các nhóm con chuẩn tắc của một nhóm thì điều này không đúng, nhưng một luật yếu hơn vẫn đúng: luật môđula của Dedekind. Trong dàn tất cả các nhóm con của nhóm nhị diện cấp 8, ngay cả luật môđula cũng không đúng. Năm nhóm con cho thấy lý do, và @fig:mdi-opening vẽ chúng. Chương này chứng minh rằng hai dàn có năm phần tử quyết định mỗi luật. Sau đó chương dùng các lọc nguyên tố để chứng minh rằng mỗi dàn phân phối là một dàn các tập. Cuối cùng, chương mô tả dàn phân phối tự do bằng các hàm Boole đơn điệu.

::: figure fig:mdi-opening {fig=a14-mdi-opening width=0.83}
Mười nhóm con của nhóm nhị diện $D_8$, sắp thứ tự theo quan hệ bao hàm, với nhóm tầm thường ở dưới cùng. Các nhóm con được đánh dấu $1$, $\langle s \rangle$, $\langle s, r^2 \rangle$, $\langle rs \rangle$ và $D_8$ lập thành một ngũ giác, và luật môđula không đúng trên chúng. Các đoạn thẳng của năm đường nối chúng trong ngũ giác có màu.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng các nhóm con chuẩn tắc của một nhóm, các môđun con của một môđun và các iđêan của một vành lập thành các dàn môđula;
- quyết định xem một dàn hữu hạn có môđula hay phân phối hay không bằng cách tìm ngũ giác $N_5$ và hình thoi $M_3$ trong dàn đó;
- chứng minh các tiêu chuẩn của Dedekind và của Birkhoff;
- dùng các đoạn chuyển vị để chứng minh rằng mọi xích tối đại trong một dàn môđula có độ dài hữu hạn đều có cùng một độ dài;
- chứng minh định lý iđêan nguyên tố cho dàn phân phối từ bổ đề Zorn, và biểu diễn mỗi dàn phân phối thành một dàn các tập;
- tính dàn phân phối tự do trên ít phần tử sinh như một dàn các hàm Boole đơn điệu.

## Kiến thức cần có

Bạn cần dàn, dàn con, đồng cấu, iđêan và lọc từ Chương 1 (@def:ltc-lattice, @def:ltc-sublattice, @def:ltc-homomorphism, @def:ltc-ideal), cùng với dàn các iđêan ở @eq:ltc-ideal-join. Các ví dụ dùng [[normal-subgroup|nhóm con chuẩn tắc]] (@def:hom-normal), [[dihedral-group|nhóm nhị diện]] (@def:grp-dihedral), [[submodule|môđun con]] (@def:modh-submodule) và [[ideal|iđêan]] của vành (@def:rng-ideal). @sec:mdi-prime-ideals dùng bổ đề Zorn (@thm:cho-zorn), và @sec:mdi-free-distributive dùng [[boolean-function|hàm Boole]] (@def:bool-function).
