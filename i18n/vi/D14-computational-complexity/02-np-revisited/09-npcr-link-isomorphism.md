---
title: "Liên kết: đẳng cấu đồ thị và nhóm hoán vị"
source: content/D14-computational-complexity/02-np-revisited/09-npcr-link-isomorphism.md
source_hash: "4da896b4"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của A3 Nhóm. Các chương sau không phụ thuộc vào mục này.

## Các phép đối xứng quyết định câu trả lời {#sec:npcr-link-permutation-groups link=A3}

Cho hai đồ thị có $n$ đỉnh. Có hay không một song ánh giữa các đỉnh đưa cạnh tới cạnh và đưa cặp đỉnh không kề tới cặp đỉnh không kề? Các thuật toán tốt nhất không thử cả $n!$ song ánh, mà tính toán với các nhóm hoán vị.

Các *tự đẳng cấu* của một đồ thị $X$, tức là các đẳng cấu từ đồ thị này lên chính nó, tạo thành một nhóm $\operatorname{Aut}(X)$ tác động lên các đỉnh (@def:act-action). Nhóm này có thể có $n!$ phần tử, nhưng một danh sách ngắn các phần tử sinh mô tả được nó. Khi đó thuật toán Schreier và Sims (@alg:alt-schreier-sims) tìm cấp của nhóm và kiểm tra một hoán vị có thuộc nhóm hay không, trong thời gian đa thức.

Cho $X$ và $Y$ là các đồ thị liên thông, và gọi $X + Y$ là đồ thị có $X$ và $Y$ là hai phần tách rời nhau. Một tự đẳng cấu của $X + Y$ đưa mỗi phần lên một phần. Vậy $X$ và $Y$ đẳng cấu khi và chỉ khi có một tự đẳng cấu đổi chỗ hai phần. Nếu mọi phần tử sinh giữ nguyên các phần, thì mọi tích của chúng cũng vậy. Vì thế ta xem có phần tử sinh nào của $\operatorname{Aut}(X + Y)$ đổi chỗ hai phần hay không. Với các đồ thị không liên thông, trước hết nối một đỉnh mới với mọi đỉnh của $X$, và một đỉnh mới khác với mọi đỉnh của $Y$. Hai đồ thị mới liên thông, và chúng đẳng cấu khi và chỉ khi $X$ và $Y$ đẳng cấu.

Vậy bài toán đẳng cấu đồ thị quy dẫn được về một câu hỏi về nhóm hoán vị: tìm các phần tử sinh của một nhóm được mô tả qua những gì mà nhóm đó giữ nguyên. Năm 1980, E. M. Luks giải bài toán này trong thời gian đa thức cho các đồ thị có bậc bị chặn [@luks1980]. Năm 2016, L. Babai đi xa hơn nhiều [@babai2016]. Định lý của ông được phát biểu ở đây mà không chứng minh.

::: theorem thm:npcr-babai (Babai) {lean="none: vượt rất xa Mathlib hiện nay"}
Có một hằng số $c$ và một thuật toán quyết định hai đồ thị có $n$ đỉnh có đẳng cấu hay không trong thời gian $\exp((\log n)^c)$, với $n \geq 3$.
:::

Một cận thuộc loại này được gọi là *tựa đa thức*. Nếu bài toán đẳng cấu đồ thị là NP-đầy đủ, thì mỗi bài toán trong $\mathrm{NP}$ sẽ có một thuật toán tựa đa thức, vì độ dài của từ mà phép quy dẫn cho ra là đa thức. Đa số chuyên gia không tin điều đó. Chương 10 đưa ra một lý do khác để cho rằng bài toán đẳng cấu đồ thị có lẽ không phải là NP-đầy đủ. Vào ngày 24 tháng 12 năm 2026, người ta chưa biết bài toán này có thuộc $\mathrm{P}$ hay không.

::: check chk:npcr-link-isomorphism
1. Cho $X$ và $Y$ là các đường đi có ba đỉnh. Đồ thị $X + Y$ có bao nhiêu tự đẳng cấu, và bao nhiêu trong số đó đổi chỗ hai phần?
2. Vì sao chỉ cần kiểm tra các phần tử sinh là đủ, dù nhóm có thể có nhiều phần tử hơn rất nhiều?
:::
