// ================= ELEMENTS =================

const addTubBtn =
    document.getElementById("add-strub");

const tubsList =
    document.getElementById("strubs-list");

const form =
    document.getElementById("calc-form");

const loader =
    document.getElementById("loader");

const results =
    document.getElementById("results");

const totalTubsEl =
    document.getElementById("res-total-strubs");

const totalWeightEl =
    document.getElementById("res-total-weight");

const totalPiecesEl =
    document.getElementById("res-total-pieces");

const downloadBtn =
    document.getElementById("download-report");

const saveBtn =
    document.getElementById("save-record");

const calculateBtn =
    document.getElementById("calculate-btn");


// ================= ROHU =================

const rohuTubs =
    document.getElementById("rohu-strubs");

const rohuPieces =
    document.getElementById("rohu-pieces");

const rohuAverage =
    document.getElementById("rohu-average");


// ================= KATLA =================

const katlaTubs =
    document.getElementById("katla-strubs");

const katlaPieces =
    document.getElementById("katla-pieces");

const katlaAverage =
    document.getElementById("katla-average");


// ================= GRASS =================

const grassTubs =
    document.getElementById("grass-strubs");

const grassPieces =
    document.getElementById("grass-pieces");

const grassAverage =
    document.getElementById("grass-average");


// ================= RB =================

const rbTubs =
    document.getElementById("rb-strubs");

const rbPieces =
    document.getElementById("rb-pieces");

const rbAverage =
    document.getElementById("rb-average");


// ================= KB =================

const kbTubs =
    document.getElementById("kb-strubs");

const kbPieces =
    document.getElementById("kb-pieces");

const kbAverage =
    document.getElementById("kb-average");


// ================= MIX =================

const mixTubs =
    document.getElementById("mix-strubs");

const mixPieces =
    document.getElementById("mix-pieces");

const mixAverage =
    document.getElementById("mix-average");


// ================= VARIABLES =================

let tubCount = 1;

let latestCalculationData = null;


// ================= REFRESH TUB NUMBERS =================

function refreshTubNumbers() {

    const allTubs =
        document.querySelectorAll(
            ".strub-item"
        );

    tubCount = allTubs.length;

    allTubs.forEach((tub, index) => {

        tub.setAttribute(
            "data-index",
            index + 1
        );

        tub.querySelector("label")
            .innerText =
            `Tub ${index + 1}`;

    });

}


// ================= ONLY NUMBERS =================

function allowOnlyNumbers(input) {

    input.addEventListener(
        "input",
        () => {

            input.value =
                input.value.replace(
                    /[^0-9]/g,
                    ""
                );

        }
    );

}


// ================= CREATE TUB =================

function createTub(
    tubNumber,
    fishType = "Rohu"
) {

    const div = document.createElement("div");

    div.classList.add("strub-item");

    div.setAttribute(
        "data-index",
        tubNumber
    );

    div.innerHTML = `

        <label>Tub ${tubNumber}</label>

        <div class="input-with-action">

            <input
                type="text"
                inputmode="numeric"
                class="pieces-input"
                placeholder="Enter pieces"
                required
            >

            <select class="fish-type">

                <option value="Rohu">Rohu</option>

                <option value="Katla">Katla</option>

                <option value="Grass">Grass</option>

                <option value="RB">RB</option>

                <option value="KB">KB</option>

                <option value="MIX">MIX</option>

            </select>

            <button
                type="button"
                class="btn-remove"
            >

                <i class="fas fa-times"></i>

            </button>

        </div>

    `;

    const input =
        div.querySelector(".pieces-input");

    allowOnlyNumbers(input);

    const select =
        div.querySelector(".fish-type");

    select.value = fishType;

    div.querySelector(".btn-remove")
        .addEventListener("click", () => {

            div.remove();

            refreshTubNumbers();

        });

    return div;

}


// ================= DEFAULT FIRST INPUT =================

const firstInput =
    document.querySelector(
        ".pieces-input"
    );

if (firstInput) {

    allowOnlyNumbers(firstInput);

}


// ================= ADD TUB =================

addTubBtn.addEventListener("click", () => {

    tubCount++;

    const allFishTypes =
        document.querySelectorAll(
            ".fish-type"
        );

    let lastFish = "Rohu";

    if (allFishTypes.length > 0) {

        lastFish =
            allFishTypes[
                allFishTypes.length - 1
            ].value;

    }

    const newTub =
        createTub(
            tubCount,
            lastFish
        );

    tubsList.appendChild(newTub);

    const newInput =
        newTub.querySelector(
            ".pieces-input"
        );

    newInput.focus();

});


// ================= CALCULATE =================

form.addEventListener(
    "submit",
    async (e) => {

    e.preventDefault();

    loader.classList.remove(
        "hidden"
    );

    calculateBtn.disabled = true;

    try {

        const buyerName =
            document.getElementById(
                "buyer_name"
            ).value.trim();

        const placeName =
            document.getElementById(
                "place"
            ).value.trim();

        const saleDate =
            document.getElementById(
                "date"
            ).value;

        const tubWeight =
            document.getElementById(
                "strub_weight"
            ).value;

        const tubItems =
            document.querySelectorAll(
                ".strub-item"
            );

        const strubs = [];

        tubItems.forEach(item => {

            const pieces =
                item.querySelector(
                    ".pieces-input"
                ).value;

            const fishType =
                item.querySelector(
                    ".fish-type"
                ).value;

            if (
                pieces !== "" &&
                !isNaN(pieces)
            ) {

                strubs.push({

                    pieces:
                        Number(pieces),

                    fish_type:
                        fishType

                });

            }

        });

        // ================= EMPTY VALIDATION =================

        if (strubs.length === 0) {

            alert(
                "Please Enter Minimum One Tub"
            );

            loader.classList.add(
                "hidden"
            );

            calculateBtn.disabled = false;

            return;

        }

        // ================= API =================

        const response = await fetch(
            "/calculate",
            {

                method: "POST",

                headers: {

                    "Content-Type":
                        "application/json"

                },

                body: JSON.stringify({

                    buyer_name:
                        buyerName,

                    place_name:
                        placeName,

                    sale_date:
                        saleDate,

                    strub_weight:
                        tubWeight,

                    strubs:
                        strubs

                })

            }
        );

        const text =
            await response.text();

        let data;

        try {

            data = JSON.parse(text);

        } catch {

            alert(
                "Backend JSON Error"
            );

            loader.classList.add(
                "hidden"
            );

            calculateBtn.disabled = false;

            return;

        }

        if (!data.success) {

            alert(data.error);

            loader.classList.add(
                "hidden"
            );

            calculateBtn.disabled = false;

            return;

        }

        // ================= STORE =================

        latestCalculationData = {

            buyer_name:
                buyerName,

            place_name:
                placeName,

            sale_date:
                saleDate,

            strub_weight:
                tubWeight,

            strubs:
                strubs,

            fish_summary:
                data.fish_summary,

            total_strubs:
                data.total_strubs,

            total_weight:
                data.total_weight,

            total_pieces:
                data.total_pieces

        };

        // ================= TOTALS =================

        totalTubsEl.innerText =
            data.total_strubs;

        totalWeightEl.innerText =
            data.total_weight;

        totalPiecesEl.innerText =
            data.total_pieces;

        // ================= ROHU =================

        rohuTubs.innerText =
            data.fish_summary.Rohu.strubs;

        rohuPieces.innerText =
            data.fish_summary.Rohu.pieces;

        rohuAverage.innerText =
            data.fish_summary.Rohu.average;

        // ================= KATLA =================

        katlaTubs.innerText =
            data.fish_summary.Katla.strubs;

        katlaPieces.innerText =
            data.fish_summary.Katla.pieces;

        katlaAverage.innerText =
            data.fish_summary.Katla.average;

        // ================= GRASS =================

        grassTubs.innerText =
            data.fish_summary.Grass.strubs;

        grassPieces.innerText =
            data.fish_summary.Grass.pieces;

        grassAverage.innerText =
            data.fish_summary.Grass.average;

        // ================= RB =================

        rbTubs.innerText =
            data.fish_summary.RB.strubs;

        rbPieces.innerText =
            data.fish_summary.RB.pieces;

        rbAverage.innerText =
            data.fish_summary.RB.average;

        // ================= KB =================

        kbTubs.innerText =
            data.fish_summary.KB.strubs;

        kbPieces.innerText =
            data.fish_summary.KB.pieces;

        kbAverage.innerText =
            data.fish_summary.KB.average;

        // ================= MIX =================

        mixTubs.innerText =
            data.fish_summary.MIX.strubs;

        mixPieces.innerText =
            data.fish_summary.MIX.pieces;

        mixAverage.innerText =
            data.fish_summary.MIX.average;

        results.classList.remove(
            "hidden"
        );

        // ================= SMOOTH SCROLL =================

        results.scrollIntoView({

            behavior: "smooth"

        });

    } catch (error) {

        console.log(error);

        alert(error);

    } finally {

        loader.classList.add(
            "hidden"
        );

        calculateBtn.disabled = false;

    }

});


// ================= SAVE RECORD =================

saveBtn.addEventListener(
    "click",
    async () => {

    if (!latestCalculationData) {

        alert(
            "Please Calculate First"
        );

        return;

    }

    try {

        const response = await fetch(
            "/save-record",
            {

                method: "POST",

                headers: {

                    "Content-Type":
                        "application/json"

                },

                body: JSON.stringify(
                    latestCalculationData
                )

            }
        );

        const data =
            await response.json();

        if (data.success) {

            alert(
                "Fish Record Saved Successfully ✅"
            );

        } else {

            alert(data.error);

        }

    } catch (error) {

        console.log(error);

        alert(error);

    }

});


// ================= DOWNLOAD REPORT =================

downloadBtn.addEventListener(
    "click",
    async () => {

    if (!latestCalculationData) {

        alert(
            "Please Calculate First"
        );

        return;

    }

    try {

        const response = await fetch(
            "/download-report",
            {

                method: "POST",

                headers: {

                    "Content-Type":
                        "application/json"

                },

                body: JSON.stringify(
                    latestCalculationData
                )

            }
        );

        const blob =
            await response.blob();

        const url =
            window.URL.createObjectURL(
                blob
            );

        const a =
            document.createElement("a");

        a.href = url;

        a.download =
            `${latestCalculationData.buyer_name}_fish_report.pdf`;

        document.body.appendChild(a);

        a.click();

        a.remove();

    } catch (error) {

        console.log(error);

        alert(error);

    }

});