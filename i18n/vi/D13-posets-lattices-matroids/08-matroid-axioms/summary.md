---
title: "Tóm tắt"
source: content/D13-posets-lattices-matroids/08-matroid-axioms/summary.md
source_hash: "d5381613"
translator: agent
reviewed_by: ""
---

- Một matroid trên một tập hữu hạn $E$ là một họ $\mathcal{I}$ các tập độc lập với ba luật. Tập rỗng là độc lập, tập con của một tập độc lập là độc lập, và một tập độc lập nhỏ hơn có thể lớn thêm nhờ một tập độc lập lớn hơn (@def:mtd-matroid). Các vectơ trên một trường bất kỳ và các rừng của một đa đồ thị là matroid (@prop:mtd-vectors, @prop:mtd-graphs); các cặp ghép của một đồ thị thì không (@ex:mtd-matchings-not).
- Mọi cơ sở có cùng kích thước, và hai cơ sở trao đổi phần tử theo cả hai chiều (@prop:mtd-bases).
- Hạng $r(A)$ là kích thước của một tập con độc lập lớn nhất của $A$. Hạng tuân theo $0 \le r(A) \le \lvert A \rvert$, tăng theo $A$, và $r(A \cup B) + r(A \cap B) \le r(A) + r(B)$; ba luật này lại định nghĩa matroid (@thm:mtd-rank). Trong một đồ thị, $r(A) = n - c(A)$ (@eq:mtd-graph-rank).
- Mạch là các tập phụ thuộc tối tiểu. Ba luật của chúng, với luật loại trừ, lại định nghĩa matroid (@thm:mtd-circuits). Một cơ sở thêm một phần tử thì chứa đúng một mạch (@prop:mtd-fundamental), và phép loại trừ có thể giữ lại một phần tử đã chọn (@prop:mtd-strong-elimination).
- Bao đóng $\operatorname{cl}(A)$ gồm các phần tử không làm tăng hạng. Nó là một toán tử bao đóng có luật trao đổi, và các luật này lại định nghĩa matroid (@thm:mtd-closure). Các tập đóng là các phẳng; dọc theo mỗi xích các phẳng không thể làm mịn thêm, hạng tăng một ở mỗi bước, và các siêu phẳng là các phẳng có hạng $r(M) - 1$ (@def:mtd-flat, @prop:mtd-flats).
- Thuật toán tham lam tìm được một cơ sở có trọng số lớn nhất với mọi trọng số khi và chỉ khi họ đã cho là một matroid (@thm:mtd-greedy). Thuật toán Kruskal và các công việc có hạn chót là hai trường hợp riêng (@prop:mtd-jobs).
- Trong một họ các tập, các tập mà một cặp ghép có thể phủ là các tập độc lập của một matroid, gọi là matroid hoành (@thm:mtd-transversal).
- Các matroid đều $U_{k,n}$, matroid Fano $F_7$, họ hàng $F_7^-$ của nó và matroid Vámos $V_8$ là các ví dụ nhỏ; các matroid hạng 3 được vẽ bằng các điểm và các đường (@sec:mtd-small). Matroid $U_{2,4}$ không biểu diễn được trên $\mathbb{F}_2$, và không có họ vectơ nào trên một trường bất kỳ cho $V_8$ (@sec:mtd-small).
- Sai khác một phép đẳng cấu, có $1, 2, 4, 8, 17$ matroid trên lần lượt $0, 1, 2, 3, 4$ phần tử, và $383172$ matroid trên chín phần tử (@sec:mtd-small).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{I}$ | họ các tập độc lập của một matroid | @sec:mtd-independence |
| $M[A]$ | matroid các cột của một ma trận $A$ | @sec:mtd-independence |
| $M(G)$ | matroid chu trình của một đa đồ thị $G$, các tập độc lập của nó là các rừng | @sec:mtd-independence |
| $M \vert X$ | thu hẹp của $M$ về một tập con $X$ | @sec:mtd-rank |
| $r(A)$ | hạng của một tập $A$, kích thước của một tập con độc lập lớn nhất của $A$; $r(M) = r(E)$ là hạng của $M$ | @sec:mtd-rank |
| $C(e, I)$ | mạch duy nhất trong $I \cup \{e\}$, với $I$ độc lập và $I \cup \{e\}$ phụ thuộc | @sec:mtd-circuits |
| $\operatorname{cl}(A)$ | bao đóng của $A$, tập các phần tử $e$ có $r(A \cup \{e\}) = r(A)$ | @sec:mtd-closure |
| $N_t(A)$ | số công việc trong $A$ có hạn chót không quá $t$ | @sec:mtd-greedy |
| $U_{k,n}$ | matroid đều hạng $k$ trên $n$ phần tử | @sec:mtd-small |
| $F_7$ | matroid Fano | @sec:mtd-small |
| $F_7^-$ | matroid không Fano, tức là matroid Fano bỏ đi một đường | @sec:mtd-small |
| $V_8$ | matroid Vámos | @sec:mtd-small |
