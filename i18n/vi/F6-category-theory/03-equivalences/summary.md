---
title: Tóm tắt
source: content/F6-category-theory/03-equivalences/summary.md
source_hash: "b6a5191b"
translator: agent
reviewed_by: ""
---

- Một đẳng cấu phạm trù là một hàm tử $F$ cùng một hàm tử $G$ sao cho $G \circ F = 1$ và $F \circ G = 1$ (@def:eqv-isomorphism). Đó cũng chính là một hàm tử song ánh trên các vật, đầy đủ và trung thành (@prop:eqv-iso-bijective). Các phạm trù $\mathsf{Ab}$ và $\mathsf{Mod}_{\mathbb{Z}}$ đẳng cấu (@prop:eqv-ab-zmod), còn $\mathrm{Mat}_K$ và $\mathsf{FinVect}_K$ thì không (@prop:eqv-mat-not-iso).
- Một tương đương phạm trù đòi các đẳng cấu tự nhiên $\eta \colon 1 \Rightarrow G \circ F$ và $\varepsilon \colon F \circ G \Rightarrow 1$ thay cho các đẳng thức (@def:eqv-equivalence). Grupoit các tập có $n$ phần tử tương đương với $\mathsf{B}S_n$ (@ex:eqv-bijections), $\mathrm{Mat}_K \simeq \mathsf{FinVect}_K$ (@thm:eqv-mat-vect), và một tiền thứ tự tương đương với tập sắp thứ tự bộ phận gồm các lớp của nó (@ex:eqv-preorder). Tương đương phạm trù có tính phản xạ, đối xứng và bắc cầu (@prop:eqv-inverse, @prop:eqv-compose).
- Một hàm tử là một phần của một tương đương khi và chỉ khi nó đầy đủ và trung thành và mỗi vật của phạm trù đích đẳng cấu với một ảnh (@thm:eqv-criterion). Hàm tử ngược được dựng nhờ một phép chọn, và nó duy nhất sai khác một đẳng cấu tự nhiên.
- Một phạm trù khung không có hai vật khác nhau nào đẳng cấu với nhau, và một khung của một phạm trù là một phạm trù con đầy, bản thân là một phạm trù khung, gặp mọi lớp các vật đẳng cấu với nhau (@def:eqv-skeleton). Mọi phạm trù tương đương với một khung, và hai khung của cùng một phạm trù thì đẳng cấu (@thm:eqv-skeleton).
- Một tương đương đối ngẫu là một tương đương $\mathcal{C}^{\mathrm{op}} \simeq \mathcal{D}$ (@def:eqv-dual). Không gian đối ngẫu cho $\mathsf{FinVect}_K^{\mathrm{op}} \simeq \mathsf{FinVect}_K$ (@thm:eqv-dual-vect), tập lũy thừa với nghịch ảnh cho $\mathsf{FinSet}^{\mathrm{op}} \simeq \mathsf{FinBool}$ (@thm:eqv-boolean), và nhóm đặc trưng làm cho các nhóm abel hữu hạn đối ngẫu với chính chúng (@prop:eqv-finite-abelian).
- Một tương đương giữ và phản ánh các đẳng cấu, các đơn cấu, các toàn cấu, các vật đầu và các vật cuối (@prop:eqv-preserves). Nó không giữ số vật. Một khái niệm tốt của lý thuyết phạm trù là một khái niệm được tương đương giữ lại.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{C} \cong \mathcal{D}$ | hai phạm trù $\mathcal{C}$ và $\mathcal{D}$ đẳng cấu | @sec:eqv-isomorphism |
| $\mathcal{C} \simeq \mathcal{D}$ | hai phạm trù $\mathcal{C}$ và $\mathcal{D}$ tương đương | @sec:eqv-equivalence |
| $\mathsf{FinVect}_K$ | phạm trù các không gian vectơ hữu hạn chiều trên một trường $K$ và các ánh xạ tuyến tính | @sec:eqv-opening |
| $\mathsf{FinBool}$ | phạm trù các đại số Boole hữu hạn và các đồng cấu của chúng | @sec:eqv-duality |
