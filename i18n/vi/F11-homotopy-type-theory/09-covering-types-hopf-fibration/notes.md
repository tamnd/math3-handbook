---
title: "Ghi chú"
source: content/F11-homotopy-type-theory/09-covering-types-hopf-fibration/notes.md
source_hash: "904317b5"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hopf mô tả ánh xạ của ông từ $S^3$ tới $S^2$ vào năm 1931, và ông dùng sự móc nối của các thớ để chỉ ra rằng nó không đồng luân với một ánh xạ hằng [@hopf1931]. Chữ H trong tên gọi H-không gian là chữ đầu của Hopf [@hatcher2002, Section 3.C]. Theo phần ghi chú của [@hottbook2013, Chapter 8], Voevodsky đã dựng dãy khớp dài của các nhóm đồng luân trong lý thuyết kiểu. Cũng phần ghi chú đó nói rằng Lumsdaine dựng phân thớ Hopf, và rằng Brunerie chứng minh không gian toàn phần của nó là $S^3$, từ đó có $\pi_2(S^2)$. Phần ghi chú cũng ghi công Hou về lý thuyết các không gian phủ và bản hình thức hóa của lý thuyết đó. Hou đã công bố một bài trình bày ngắn về các không gian phủ trong lý thuyết kiểu [@hou2015].

## Đi tiếp từ đây

Chương 10 chứng minh định lý Freudenthal. Cùng với @cor:hfib-sphere-groups, nó cho $\pi_3(S^2) \cong \mathbb{Z}$, và cùng với @thm:hfib-hopf, nó chỉ ra rằng ánh xạ $\pi_1(S^1) \to \pi_2(S^2)$ của phép treo là một đẳng cấu. Dãy khớp dài của @thm:hfib-long-exact và các ánh xạ liên thông của @prop:hfib-connected-map cũng là các công cụ ở đó.

Buchholtz, van Doorn và Rijke phát triển một lý thuyết các nhóm bậc cao, trong đó một nhóm là không gian vòng của một kiểu $0$-liên thông có điểm gốc [@buchholtzvandoornrijke2018]. Theo cách nhìn này, @thm:hfib-coverings nói rằng một phủ của một kiểu như thế là một tập hợp có tác động của nhóm của nó, như trong A3. Buchholtz và Rijke chỉ ra rằng không gian xạ ảnh thực vô hạn chiều là kiểu của các kiểu có hai phần tử [@buchholtzrijke2017]. @exr:hfib-two-torsors tính không gian vòng của kiểu này.

## Sách khác

[@hottbook2013, Section 8.4] trình bày các dãy thớ và dãy khớp dài, và Mục 8.5 của cuốn đó trình bày các H-không gian, phép dựng Hopf và phân thớ Hopf. Cuốn sách định nghĩa dãy thớ bằng các thớ lặp, như ta làm trong @sec:hfib-fibres. Chứng minh tính khớp của chúng ta đi qua các không gian vòng của các thớ (@lem:hfib-loops-fibre). [@hatcher2002, Section 4.2] trình bày dãy khớp dài cổ điển của một phân thớ và phân thớ Hopf. Mimram và Oleon phân loại các phủ của một kiểu và tính các phủ của các không gian thấu kính [@mimramoleon2026].
