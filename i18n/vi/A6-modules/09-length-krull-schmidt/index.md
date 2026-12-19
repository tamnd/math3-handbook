---
title: Điều kiện dây chuyền, độ dài và định lý Krull-Schmidt
source: content/A6-modules/09-length-krull-schmidt/index.md
source_hash: "52731109"
translator: agent
reviewed_by: ""
---

Nhóm $\mathbb{Z}/12$ có sáu nhóm con, và mỗi dây chuyền từ $0$ đến $\mathbb{Z}/12$ mà không thể làm dài thêm đều có ba bước (@fig:flen-opening). Các bước có cỡ $2$, $2$ và $3$ theo một thứ tự nào đó. Chương này chỉ ra rằng điều tương tự đúng cho mỗi môđun thỏa mãn cả hai điều kiện dây chuyền: số bước, tức là độ dài, và các thương đơn không phụ thuộc vào dây chuyền. Sau đó ta dùng độ dài để tách một môđun thành các mảnh không tách được nữa, và ta chỉ ra rằng các mảnh này là duy nhất sai khác một đẳng cấu. Dạng Jordan của một ma trận là một trường hợp của kết quả này.

::: figure fig:flen-opening {fig=a6-flen-opening width=0.8}
Các nhóm con của $\mathbb{Z}/12$, với $(d)$ là nhóm con sinh bởi $d$. Một đoạn thẳng nối hai nhóm con khi một nhóm là nhóm con có chỉ số nguyên tố của nhóm kia, và chỉ số được ghi trên đoạn thẳng. Màu nhấn đánh dấu dãy hợp thành $\mathbb{Z}/12 \supset (2) \supset (4) \supset 0$, với các thương $\mathbb{Z}/2$, $\mathbb{Z}/2$ và $\mathbb{Z}/3$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- kiểm tra một môđun có thỏa mãn điều kiện dây chuyền tăng và điều kiện dây chuyền giảm hay không, ở bên trái và ở bên phải;
- tìm một dãy hợp thành và độ dài của một môđun, và dùng tính cộng tính của độ dài;
- tìm phân tích Fitting của một tự đồng cấu của một môđun có độ dài hữu hạn;
- kiểm tra một vành có là vành địa phương hay không;
- viết một môđun có độ dài hữu hạn thành một tổng trực tiếp của các môđun không phân tích được, và dùng tính duy nhất của các hạng tử.

## Kiến thức cần có

Bạn cần [[noetherian-module|môđun Noether]] và [[artinian-ring|vành Artin]] (@thm:noeth-equivalent, @prop:noeth-module-extension), và [[composition-series|dãy hợp thành]] của các nhóm (@thm:jh-schreier). Bạn cũng cần các định lý đẳng cấu cho môđun (@thm:modh-isomorphism-theorems), [[endomorphism-ring|vành tự đồng cấu]] và các lũy đẳng của chúng (@thm:lmod-summands-idempotents), các [[prufer-group|nhóm Prüfer]] (@prop:injf-prufer), và dạng ước sơ cấp trên một miền iđêan chính (@thm:snf-elementary). @sec:flen-krull-schmidt dùng iđêan $I = (2, 1 + \sqrt{-5})$ của @sec:proj-ideal.
