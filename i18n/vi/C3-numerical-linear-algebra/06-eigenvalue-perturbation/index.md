---
title: Lý thuyết nhiễu loạn cho trị riêng
source: content/C3-numerical-linear-algebra/06-eigenvalue-perturbation/index.md
source_hash: "c18a24e3"
translator: agent
reviewed_by: ""
---

@fig:ept-opening cho thấy các trị riêng của một khối Jordan cấp 16 sau khi một phần tử cỡ $10^{-16}$ được thêm vào góc của nó. Trị riêng 0 đã tách thành 16 trị riêng nằm trên đường tròn bán kính 0.1.

::: figure fig:ept-opening {fig=c3-ept-opening width=0.9}
Trị riêng 0 của khối Jordan $J$ cấp 16 (màu đen), và 16 trị riêng của $J + E$, trong đó $E$ có một phần tử duy nhất $10^{-16}$ ở góc $(16, 1)$ (màu nhấn). Chúng nằm trên đường tròn $\lvert z \rvert = 0.1$ (nét đứt); các giá trị tính được có môđun 0.1 tới 12 chữ số.
:::

Một trị riêng tính được là trị riêng đúng của một ma trận gần đó, nên độ chính xác của nó là một câu hỏi của lý thuyết nhiễu loạn. Các trị riêng của $A + E$ có thể nằm cách các trị riêng của $A$ bao xa?

Với một ma trận chuẩn tắc, câu trả lời là nhiều nhất $\lVert E \rVert_2$. Với các ma trận khác, nó phụ thuộc vào việc ma trận cách tính chuẩn tắc bao xa, điều mà ta đo bằng số điều kiện của các trị riêng, độ lệch khỏi tính chuẩn tắc và các giả phổ. Các ma trận Hermite có các chặn sắc cho trị riêng và cho không gian con bất biến.

Các chương trình nằm trong `examples/C3/pspec/`.

## Mục tiêu

Sau chương này, bạn có thể:

- tính các vectơ riêng trái và phải của một trị riêng đơn và số điều kiện của nó;
- chặn các trị riêng của $A + E$ bằng định lý Bauer-Fike và bằng độ lệch khỏi tính chuẩn tắc của Henrici;
- chặn các trị riêng của một ma trận Hermite bị nhiễu bằng các định lý Weyl, Hoffman-Wielandt và Kato-Temple;
- tìm các góc chính tắc giữa hai không gian con và chặn độ quay của một không gian con bất biến bằng định lý sin theta;
- định nghĩa các giả phổ theo ba cách tương đương và tính chúng trên một lưới;
- tính miền giá trị số, và đọc ra sự tăng trưởng tạm thời của $\lVert A^k \rVert$ và $\lVert e^{tA} \rVert$ từ nó và từ các giả phổ.

## Kiến thức cần có

Từ A2 bạn cần [[eigenvalue|trị riêng]] và [[eigenvector|vectơ riêng]], [[schur-form|dạng Schur]] (@thm:spec-schur), các ma trận [[normal-operator|chuẩn tắc]] và [[self-adjoint-operator|Hermite]], định lý Gershgorin (@thm:man-gershgorin), định lý Bauer-Fike (@prop:man-bauer-fike), và các định lý Courant-Fischer và Weyl (@thm:man-courant-fischer, @cor:man-weyl). Từ C1 bạn cần [[eigenvalue-condition-number|số điều kiện của trị riêng]] (@def:evc-eigenvalue-condition, @prop:evc-condition-first-order) và khối Jordan bị nhiễu (@prop:evc-jordan-perturbation). Từ A1 và Chương 5 bạn cần [[singular-value|giá trị kỳ dị]] và [[spectral-norm|chuẩn phổ]].
