---
title: Định lý Schur-Horn và định lý Lidskii
source: content/A17-matrix-analysis/04-schur-horn/index.md
source_hash: "9969603c"
translator: agent
reviewed_by: ""
---

Ma trận đối xứng thực $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ có các trị riêng $3$ và $1$, và đường chéo của nó là $(2, 2)$. Đường chéo đều hơn các trị riêng. Chương này làm cho nhận xét đó trở nên chính xác. @fig:shor-hexagon cho thấy các đường chéo của nhiều ma trận Hermite có các trị riêng $3, 1, 0$. Đường chéo của một ma trận Hermite bị trội bởi các trị riêng của nó. Ngược lại, mỗi danh sách bị trội bởi các trị riêng là đường chéo của một ma trận như vậy. Nửa thứ nhất là của I. Schur, nửa thứ hai là của A. Horn.

::: figure fig:shor-hexagon {fig=a17-shor-hexagon width=0.95}
Các đường chéo của $2000$ ma trận Hermite phức ngẫu nhiên $U \operatorname{diag}(3, 1, 0) U^*$, được vẽ trong mặt phẳng $x_1 + x_2 + x_3 = 4$ như trong @fig:majz-hexagon. Ở đây mỗi điểm là đường chéo của một ma trận đã được tính. Mọi điểm đều nằm trong lục giác có các đỉnh là sáu thứ tự của $(3, 1, 0)$, và chúng đến gần mỗi phần của lục giác. Chấm đen ở tâm là $(4/3, 4/3, 4/3)$, đường chéo của một ma trận của @sec:shor-horn.
:::

Cùng những ý tưởng ấy so sánh các trị riêng của hai ma trận Hermite với các trị riêng của hiệu của chúng. Định lý Lidskii nói rằng $\lambda(A) - \lambda(B)$ bị trội bởi $\lambda(A - B)$. Trên đường đi, ta gặp các trung bình của các liên hợp unita, việc xóa các khối nằm ngoài đường chéo, và vết của các hàm lồi của ma trận. Mục cuối hỏi những danh sách nào là các trị riêng của $A + B$ khi các trị riêng của $A$ và của $B$ đã cho. Mục đó chỉ ra định lý Lidskii dừng lại ở đâu.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng đường chéo của một ma trận Hermite bị trội bởi các trị riêng của nó;
- dựng một ma trận đối xứng thực có đường chéo cho trước và các trị riêng cho trước;
- mô tả tập mọi đường chéo với các trị riêng cho trước, và các đường chéo của các phép chiếu;
- viết một phép giữ khối chéo thành một trung bình của các liên hợp unita, và dùng vết của một hàm lồi của một ma trận;
- chứng minh định lý Lidskii theo hai cách, và chặn các trị riêng của $A + B$ từ cả hai phía;
- giải bài toán về các trị riêng của một tổng với $n = 2$, và giải thích vì sao định lý Lidskii không đủ với $n = 4$.

## Kiến thức cần có

Từ A1 bạn cần các [[permutation-matrix|ma trận hoán vị]] (@def:permutation-matrix), các [[orthogonal-projection|phép chiếu trực giao]] (@def:orthogonal-projection) và [[trace|vết]]. Từ A2 bạn cần các ma trận Hermite (@def:cip-self-adjoint), các ma trận unita (@def:cip-unitary), định lý phổ (@thm:spec-complex) và phân tích giá trị kỳ dị (@cor:spec-svd). Từ N1 bạn cần các [[convex-function|hàm lồi]] (@def:convex-function), bất đẳng thức Jensen (@prop:jensen-finite) và định lý giá trị trung gian (@thm:intermediate-value).

Từ Chương 2 bạn cần [[ky-fan-maximum-principle|nguyên lý cực đại Ky Fan]] (@cor:wmin-fan-sum), các bất đẳng thức Weyl (@thm:wmin-weyl) và các trị riêng đơn điệu (@prop:wmin-monotone). Từ Chương 3 bạn cần [[majorization|tính trội]], các [[t-transform|phép biến đổi T]] (@lem:majz-transfers), định lý của Hardy, Littlewood và Pólya (@thm:majz-hlp) và [[weak-majorization|tính trội yếu]] (@thm:majz-weak). Mục 4.6 cũng dùng [[wielandt-minimax|nguyên lý minimax Wielandt]] (@thm:wmin-wielandt) cho chứng minh thứ hai của nó.

Mục 4.1 tới 4.3 và Mục 4.6 là phần lõi. Mục 4.6 không dùng Mục 4.4 và 4.5, và Chương 5, 6 và 10 dùng Mục 4.2, 4.3 và 4.6 nhiều nhất.
