import gradio as gr
import os
from predict import predict_price

from visualizations import (
    generate_plot,
    get_dataset_stats
)


def predict_car_price(
    city,
    highway,
    horsepower,
    bore,
    engine_size,
    curb_weight,
    wheel_base,
    length,
    width,
    fuel_type
):

    payload = {
        "city-L/100km": city,
        "highway-L/100km": highway,
        "horsepower": horsepower,
        "bore": bore,
        "engine-size": engine_size,
        "curb-weight": curb_weight,
        "wheel-base": wheel_base,
        "length": length,
        "width": width,
        "fuel_gas": fuel_type == "gas",
        "fuel_diesel": fuel_type == "diesel"
    }

    try:
        prediction = predict_price(payload)

        return f"Estimated Price: ${prediction:,.2f}"

    except Exception as e:
        return f"Prediction Error: {str(e)}"


with gr.Blocks(title="Car Price Prediction System") as demo:

    gr.Markdown("""
    # 🚗 Car Price Prediction System

    Predict used car prices using Machine Learning and explore dataset insights through interactive visualizations.
    """)

    # ==================================================
    # TAB 1 - PRICE PREDICTION
    # ==================================================

    with gr.Tab("🚗 Predict Price"):

        with gr.Row():

            with gr.Column():

                city = gr.Number(
                    label="City Fuel Consumption (L/100km)",
                    value=11.19
                )

                highway = gr.Number(
                    label="Highway Fuel Consumption (L/100km)",
                    value=8.70
                )

                horsepower = gr.Number(
                    label="Horsepower",
                    value=111
                )

                bore = gr.Number(
                    label="Bore",
                    value=3.47
                )

                engine_size = gr.Number(
                    label="Engine Size",
                    value=130
                )

            with gr.Column():

                curb_weight = gr.Number(
                    label="Curb Weight",
                    value=2548
                )

                wheel_base = gr.Number(
                    label="Wheel Base",
                    value=88.6
                )

                length = gr.Number(
                    label="Length",
                    value=0.811
                )

                width = gr.Number(
                    label="Width",
                    value=0.890
                )

                fuel_type = gr.Dropdown(
                    choices=["gas", "diesel"],
                    value="gas",
                    label="Fuel Type"
                )

        gr.Examples(
            examples=[
                [11.19, 8.70, 111, 3.47, 130, 2548, 88.6, 0.811, 0.890, "gas"],
                [9.50, 7.20, 154, 3.62, 181, 3050, 94.5, 0.890, 0.920, "gas"],
                [7.00, 5.50, 95, 3.20, 110, 2200, 93.6, 0.760, 0.840, "diesel"]
            ],
            inputs=[
                city,
                highway,
                horsepower,
                bore,
                engine_size,
                curb_weight,
                wheel_base,
                length,
                width,
                fuel_type
            ]
        )

        predict_button = gr.Button(
            "Predict Price",
            variant="primary"
        )

        prediction_output = gr.Textbox(
            label="Predicted Car Price"
        )

        predict_button.click(
            fn=predict_car_price,
            inputs=[
                city,
                highway,
                horsepower,
                bore,
                engine_size,
                curb_weight,
                wheel_base,
                length,
                width,
                fuel_type
            ],
            outputs=prediction_output
        )

    # ==================================================
    # TAB 2 - VISUAL ANALYTICS
    # ==================================================

    with gr.Tab("📊 Visual Analytics"):

        gr.Markdown(
            "Select a visualization to explore relationships within the dataset."
        )

        plot_choice = gr.Dropdown(
            choices=[
                "Price Distribution",
                "Correlation Heatmap",
                "Horsepower vs Price",
                "Engine Size vs Price",
                "Fuel Type vs Price",
                "Body Style vs Price",
                "Top 10 Brands",
                "Curb Weight vs Price",
                "Width vs Price"
            ],
            value="Price Distribution",
            label="Visualization Type"
        )
        #updated visualization
        plot_output = gr.Plot(
            value=generate_plot("Price Distribution"),
            label="Visualization"
        )
        plot_choice.change(
            fn=generate_plot,
            inputs=plot_choice,
            outputs=plot_output
        )   


    # ==================================================
    # TAB 3 - DATASET INSIGHTS
    # ==================================================

    with gr.Tab("📈 Dataset Insights"):

        gr.Markdown(
            "Quick summary statistics from the automobile dataset."
        )

        stats_button = gr.Button(
            "Load Dataset Statistics",
            variant="primary"
        )

        stats_output = gr.Markdown()

        stats_button.click(
            fn=get_dataset_stats,
            outputs=stats_output
        )




if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    print("PORT =", os.environ.get("PORT"))
    demo.launch(

    server_name="0.0.0.0",

    server_port=port,

    share=False

    )
