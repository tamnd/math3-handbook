---
title: "Ghi chú"
source: content/A20-kac-moody-algebras/04-real-imaginary-roots/notes.md
source_hash: "b6430fff"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1934, Coxeter phân loại các nhóm hữu hạn sinh bởi các phép phản xạ trong một không gian Euclid, và các nhóm vô hạn rời rạc loại này [@coxeter1934]. Các nhóm Weyl afin của Mục 4.8 nằm trong số các nhóm vô hạn ấy. Năm 1968, Kac [@kac1968] và Moody [@moody1968] độc lập xây dựng các đại số Lie từ các ma trận Cartan suy rộng. Lý thuyết về các nhóm Coxeter, với phép trình bày và tác động của chúng trên một không gian thực, có trong [@bourbaki1968, Chapters 4 to 6] và trong [@humphreys1990, Chapter 5]. Với nhóm Weyl, nón Tits, các nghiệm thực và nghiệm ảo và tập $\mathcal{K}$, ta theo [@kac1990, Chapters 3 and 5].

## Đi tiếp từ đây

Chương 5 đồng nhất các đại số afin không xoắn với các mở rộng trung tâm của các đại số vòng, và tìm các bội của các nghiệm $n\delta$. Chương 6 dùng @lem:rirt-integrable-invariant cho các môđun mà các $e_i$ và $f_i$ lũy linh địa phương, và Chương 7 dùng lại nó cho các hệ thức Serre. Công thức đặc trưng của Chương 7 là một tổng trên $W$ với các dấu $(-1)^{\ell(w)}$. Trong Chương 8, tích nửa trực tiếp $W = T \rtimes \dot W$ biến mẫu thức của công thức ấy thành các đồng nhất thức Macdonald. Chương 10 dùng các phép tịnh tiến $t_\beta$ trên các trọng có $\langle \lambda, K \rangle$ cố định.

Trong Mathlib [@mathlib2026], `CoxeterMatrix` và `CoxeterSystem` mô tả một nhóm bằng phép trình bày của @thm:rirt-coxeter, với phần tử $0$ thay cho $m_{ij} = \infty$. `IsCoxeterGroup` nói rằng một phép trình bày như vậy tồn tại.

## Sách khác

[@kac1990, Chapter 3] định nghĩa $W$ và nón Tits, [@kac1990, Chapter 5] trình bày các nghiệm thực và nghiệm ảo, và [@kac1990, Chapter 6] trình bày các hệ nghiệm afin và nhóm Weyl afin. [@carter2005] trình bày cùng nội dung cho các đại số afin, sau các đại số kiểu hữu hạn. [@humphreys1990] trình bày các nhóm Coxeter và các nhóm phản xạ afin mà không dùng đại số Lie.

## Cùng trao đổi

1. Một nghiệm thực có bội $1$, nhưng một nghiệm ảo có thể có bội lớn. Bước nào trong chứng minh của @prop:rirt-real không còn đúng với một nghiệm ảo?
2. Phép trình bày của @thm:rirt-coxeter không dùng dạng bất biến nào. Những phần nào của chương này cần dạng ấy, và vì sao?
3. Với một ma trận afin, nón Tits là một nửa không gian cùng với một đường thẳng. Vẽ nón này cho $A_1^{(1)}$ và giải thích vì sao các điểm của $\langle \delta, h \rangle = 0$ nằm ngoài $\mathbb{R}K$ không được phủ.
4. Giải thích cho một người bạn vì sao nhóm Weyl của $A_1^{(1)}$ tác động trên một đường thẳng bằng các ánh xạ $s \mapsto 2 - s$ và $s \mapsto -s$, và vì sao điều này làm cho nó vô hạn.
5. Dự án nhỏ: dùng chương trình `examples/A20/roots`, hoặc chương trình của bạn, cho các ma trận $(2, -a; -a, 2)$ với $a = 3, 4, 5$. Vẽ các nghiệm thực và các nghiệm ảo có chiều cao nhiều nhất $20$, và so sánh hệ số góc của hai đường thẳng biên.
